"""ACP server: sign-in, two-step codes, roles and a database for the dashboards.

    python build.py
    python server.py adduser you@example.com otml Owner
    python server.py                      (http://127.0.0.1:8000/login)

Standard library only. It listens on this computer only; put HTTPS (Caddy) in
front and set ACP_SECURE=1 before anyone else uses it.
"""
import base64, getpass, hashlib, hmac, json, os, secrets, sqlite3, struct, sys, time
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import booking

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site" / "acp"
DB = os.environ.get("ACP_DB", str(ROOT / "acp.db"))
IDLE = 30 * 60
COMPANIES = {"afro": "dashboard-afrotrack.html", "otml": "dashboard-otml.html"}
ROLES = ("Owner", "Manager", "Sales", "Driver", "Installer", "Finance")
ASSETS = {"acp.css": "text/css", "acp.js": "text/javascript", "settings.js": "text/javascript", "crm.js": "text/javascript"}

SHIM = """(()=>{const c=document.body.className;
const call=(m,u,b)=>{const x=new XMLHttpRequest();x.open(m,u,false);x.setRequestHeader("X-ACP","1");x.send(b);return x};
const got=call("GET","/api/"+c);if(got.status!==200){location.replace("/login");return}
const state=JSON.parse(got.responseText),set=Storage.prototype.setItem;
const keys={[c==="otml"?"acp-otml-v1":"acp-afrotrack-v1"]:"records",[`acp-${c}-settings`]:"settings"};
for(const [k,kind] of Object.entries(keys)){const d=state[kind];d?set.call(localStorage,k,JSON.stringify(d.value)):localStorage.removeItem(k)}
Storage.prototype.setItem=function(k,v){set.call(this,k,v);const kind=keys[k];if(!kind)return;
const r=call("PUT",`/api/${c}/${kind}`,JSON.stringify({version:state[kind]?.version||0,value:JSON.parse(v)}));
if(r.status===200){state[kind]={version:JSON.parse(r.responseText).version};return}
alert(r.status===403?"Your role does not allow this change.":r.status===409?"Someone else changed this. Reloading.":"Not saved. Please sign in again.");location.reload()};
})();"""

LOGIN = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sign in | ACP</title><style>body{font:16px/1.5 system-ui,sans-serif;background:#0e1a17;display:grid;place-items:center;min-height:100vh;margin:0}
form{background:#fff;padding:28px;border-radius:14px;width:min(360px,90vw)}label{display:block;font-weight:700;margin:0 0 12px}
input,select,button{font:inherit;width:100%;box-sizing:border-box;padding:11px;margin-top:4px}button{background:#0d763c;color:#fff;border:0;border-radius:8px}</style>
<form method="post" action="/login"><h1>Sign in</h1><p role="alert">MESSAGE</p>
<label>Business<select name="company"><option value="afro">Afrotrack</option><option value="otml">On the Move Laundry</option></select></label>
<label>Email<input name="email" type="email" required></label><label>Password<input name="password" type="password" required></label>
<label>6-digit code<input name="code" inputmode="numeric" autocomplete="one-time-code" required></label><button>Sign in</button></form></html>"""


def db():
    con = sqlite3.connect(DB, timeout=10)
    con.executescript("""
    create table if not exists users(email text, company text, role text, salt blob, hash blob, totp text,
        step integer default 0, primary key(email, company));
    create table if not exists sessions(token text primary key, email text, company text, seen real);
    create table if not exists state(company text, kind text, value text, version integer, primary key(company, kind));
    create table if not exists audit(at real, email text, company text, action text);
    """)
    return con


def hash_password(password, salt):
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)


def totp(secret, step):
    mac = hmac.new(base64.b32decode(secret), struct.pack(">Q", step), hashlib.sha1).digest()
    start = mac[-1] & 15
    number = struct.unpack(">I", mac[start:start + 4])[0] & 0x7FFFFFFF
    return f"{number % 1000000:06d}"


def add_user(con, email, company, role, password):
    if company not in COMPANIES or role not in ROLES or len(password) < 12:
        raise ValueError("Use company afro or otml, a known role and 12+ characters")
    salt, secret = secrets.token_bytes(16), base64.b32encode(secrets.token_bytes(20)).decode()
    with con:
        con.execute("insert or replace into users values(?,?,?,?,?,?,0)",
                    (email.lower(), company, role, salt, hash_password(password, salt), secret))
        con.execute("delete from sessions where email=? and company=?", (email.lower(), company))
    return secret


def allowed(con, company, role, permission):
    if role == "Owner":
        return True
    row = con.execute("select value from state where company=? and kind='settings'", (company,)).fetchone()
    chosen = (json.loads(row[0]).get("roles") or {}) if row else {}
    default = (permission == "View records"
               or (role == "Manager" and permission != "Manage settings")
               or (role == "Sales" and permission == "Edit records"))
    return chosen.get(f"{role}|{permission}", default)


FAILS = {}  # email -> times of recent failed sign-ins


class Handler(BaseHTTPRequestHandler):
    def send(self, status, body="", kind="text/html", headers=()):
        data = body if isinstance(body, bytes) else body.encode()
        self.send_response(status)
        for name, value in [("Content-Type", kind), ("Content-Length", str(len(data))), ("Cache-Control", "no-store"),
                            ("X-Frame-Options", "DENY"), ("X-Content-Type-Options", "nosniff"), *headers]:
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(data)

    def token(self):
        cookie = SimpleCookie(self.headers.get("Cookie", "")).get("acp")
        return hashlib.sha256(cookie.value.encode()).hexdigest() if cookie else ""

    def user(self, con):
        row = con.execute("select s.email, s.company, u.role, s.seen from sessions s join users u "
                          "using(email, company) where token=?", (self.token(),)).fetchone()
        if not row or time.time() - row[3] > IDLE:
            return None
        with con:
            con.execute("update sessions set seen=? where token=?", (time.time(), self.token()))
        return row[:3]

    def do_GET(self):
        path = urlsplit(self.path).path
        con = db()
        try:
            if path == "/book":
                return self.send(200, booking.page())
            if path == "/login":
                return self.send(200, LOGIN.replace("MESSAGE", ""))
            if path in ("/", "/sign-in.html", "/index.html", "/acp/sign-in.html"):  # also sign out
                with con:
                    con.execute("delete from sessions where token=?", (self.token(),))
                return self.send(303, headers=[("Location", "/login"), ("Clear-Site-Data", '"storage"')])
            name = path.lstrip("/")
            if name in ASSETS:
                return self.send(200, (SITE / name).read_bytes(), ASSETS[name])
            if name == "session.js":
                return self.send(200, SHIM, "text/javascript")
            user = self.user(con)
            if not user:
                return self.send(303, headers=[("Location", "/login")])
            email, company, role = user
            if name == COMPANIES[company]:
                page = (SITE / name).read_text(encoding="utf-8")
                return self.send(200, page.replace('<script src="settings.js">',
                                                   '<script src="session.js"></script><script src="settings.js">'))
            if path == f"/api/{company}" and allowed(con, company, role, "View records"):
                rows = con.execute("select kind, value, version from state where company=?", (company,)).fetchall()
                manage = allowed(con, company, role, "Manage settings")
                return self.send(200, json.dumps({k: {"value": json.loads(v), "version": n} for k, v, n in rows
                                                  if k == "records" or manage}), "application/json")
            return self.send(403, "Not available for your account")
        finally:
            con.close()

    def body(self):
        length = int(self.headers.get("Content-Length") or 0)
        if not 0 < length <= 1_000_000:
            raise ValueError("bad size")
        return self.rfile.read(length).decode()

    def do_POST(self):
        if urlsplit(self.path).path == "/book":
            con = db()
            try:
                if int(self.headers.get("Content-Length") or 0) > 4000:
                    return self.send(400)
                form = {k: v[0] for k, v in parse_qs(self.body()).items()}
                status, message = booking.submit(con, form, self.client_address[0])
                return self.send(status, booking.page(message))
            except ValueError:
                return self.send(400)
            finally:
                con.close()
        if urlsplit(self.path).path != "/login":
            return self.send(404)
        con = db()
        try:
            form = {k: v[0] for k, v in parse_qs(self.body()).items()}
            email, company = form.get("email", "").lower(), form.get("company", "")
            recent = [t for t in FAILS.get(email, []) if time.time() - t < 900]
            if len(recent) >= 5:
                return self.send(429, LOGIN.replace("MESSAGE", "Too many attempts. Wait 15 minutes."))
            row = con.execute("select salt, hash, totp, step from users where email=? and company=?",
                              (email, company)).fetchone()
            now, used = int(time.time() // 30), None
            if row and hmac.compare_digest(hash_password(form.get("password", ""), row[0]), row[1]):
                code = form.get("code", "").replace(" ", "")
                used = next((s for s in (now - 1, now, now + 1) if s > row[3] and totp(row[2], s) == code), None)
            if used is None:
                FAILS[email] = recent + [time.time()]
                return self.send(401, LOGIN.replace("MESSAGE", "Those details did not match."))
            FAILS.pop(email, None)
            token = secrets.token_urlsafe(32)
            with con:
                con.execute("update users set step=? where email=? and company=?", (used, email, company))
                con.execute("insert into sessions values(?,?,?,?)",
                            (hashlib.sha256(token.encode()).hexdigest(), email, company, time.time()))
                con.execute("insert into audit values(?,?,?,?)", (time.time(), email, company, "signed in"))
            secure = "; Secure" if os.environ.get("ACP_SECURE") == "1" else ""
            return self.send(303, headers=[("Location", "/" + COMPANIES[company]),
                             ("Set-Cookie", f"acp={token}; HttpOnly; SameSite=Strict; Path=/{secure}")])
        except ValueError:
            return self.send(400)
        finally:
            con.close()

    def do_PUT(self):
        con = db()
        try:
            user = self.user(con)
            if not user or self.headers.get("X-ACP") != "1":
                return self.send(401)
            email, company, role = user
            kind = {f"/api/{company}/records": "records", f"/api/{company}/settings": "settings"}.get(self.path)
            need = "Edit records" if kind == "records" else "Manage settings"
            if not kind or not allowed(con, company, role, need):
                return self.send(403)
            sent = json.loads(self.body())
            value, version = sent["value"], sent["version"]
            if not isinstance(value, list if kind == "records" else dict):
                return self.send(400)
            with con:
                con.execute("begin immediate")
                row = con.execute("select version from state where company=? and kind=?", (company, kind)).fetchone()
                if version != (row[0] if row else 0):
                    return self.send(409)
                con.execute("insert or replace into state values(?,?,?,?)",
                            (company, kind, json.dumps(value), version + 1))
                con.execute("insert into audit values(?,?,?,?)", (time.time(), email, company, f"changed {kind}"))
            return self.send(200, json.dumps({"version": version + 1}), "application/json")
        except (ValueError, KeyError, TypeError):
            return self.send(400)
        finally:
            con.close()


if __name__ == "__main__":
    if sys.argv[1:2] == ["adduser"] and len(sys.argv) == 5:
        secret = add_user(db(), *sys.argv[2:], getpass.getpass("Password (12+ characters): "))
        print("Add this key to an authenticator app (time-based):", secret)
    else:
        print("ACP on http://127.0.0.1:8000/login")
        ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
