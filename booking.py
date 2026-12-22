"""Public pick-up booking page for On the Move. Bookings go straight into the dashboard."""
import json, re, time
from datetime import date, datetime, timedelta
from html import escape

SERVICES = {"wash": "Wash, tumble dry and fold", "iron": "Wash, fold and iron", "ironOnly": "Iron only or dry only",
            "curtain": "Normal curtains", "blockout": "Block-out curtains", "duvet": "Duvet, king",
            "suit": "Two piece suit", "shirt": "Shirt, dry clean", "shoe": "Sneaker or shoe cleaning"}
AREAS = ["Sandton", "Bryanston", "Hyde Park", "Rivonia", "Morningside", "Rosebank", "Parktown", "Northcliff",
         "Randburg", "Sunninghill", "Lonehill", "Fourways", "Midrand"]
TIMES = [f"{hour:02d}:00" for hour in range(9, 17)]
SEEN = {}  # address of sender -> times of recent bookings


def page(message=""):
    options = lambda pairs: "".join(f'<option value="{v}">{escape(t)}</option>' for v, t in pairs)
    field = lambda label, name, kind="text", extra="": f'<label>{label}<input name="{name}" type="{kind}" required {extra}></label>'
    today = date.today()
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Book a pick-up | On the Move Laundry</title><style>body{{font:16px/1.5 system-ui,sans-serif;background:#f2f8fb;margin:0;padding:16px}}
main{{max-width:460px;margin:auto;background:#fff;padding:22px;border-radius:14px}}label{{display:block;font-weight:700;margin-bottom:12px}}
input,select,button{{font:inherit;box-sizing:border-box;width:100%;padding:11px;margin-top:4px}}button{{background:#0b6b9c;color:#fff;border:0;border-radius:8px}}
.tick input{{width:auto;margin-right:8px}}.trap{{position:absolute;left:-9999px}}</style>
<main><h1>Book a pick-up</h1><p role="status">{escape(message)}</p><form method="post" action="/book">
{field("Your name", "name", extra='maxlength="80"')}{field("Cellphone", "phone", "tel", 'maxlength="20"')}
{field("Street address", "address", extra='maxlength="150"')}<label>Area<select name="area">{options((a, a) for a in AREAS)}</select></label>
<label>Service<select name="service">{options(SERVICES.items())}</select></label>
{field("About how many kg or items?", "qty", "number", 'min="1" max="200" value="9"')}
{field("Pick-up date", "date", "date", f'min="{today}" max="{today + timedelta(30)}"')}
<label>Time<select name="time">{options((t, t) for t in TIMES)}</select></label>
<label class="trap">Leave empty<input name="website" tabindex="-1" autocomplete="off"></label>
<label class="tick"><input type="checkbox" name="agree" required>You may use these details to handle my booking.</label>
<button>Book pick-up</button></form></main></html>"""


def submit(con, form, sender):
    """Return (status, message). Saves the booking when everything checks out."""
    recent = [t for t in SEEN.get(sender, []) if time.time() - t < 3600]
    if len(recent) >= 5:
        return 429, "Too many bookings from this connection. Please phone us."
    try:
        name, address = form["name"].strip()[:80], form["address"].strip()[:150]
        phone = re.sub(r"[^\d+]", "", form["phone"])
        day, qty = date.fromisoformat(form["date"]), int(form["qty"])
        slot = datetime.fromisoformat(f"{day}T{form['time']}")
        ok = (name and address and 9 <= len(phone) <= 15 and 1 <= qty <= 200 and form["agree"]
              and not form.get("website") and form["area"] in AREAS and form["service"] in SERVICES
              and form["time"] in TIMES and datetime.now() < slot and day <= date.today() + timedelta(30))
    except (KeyError, ValueError):
        ok = False
    if not ok:
        return 400, "Please check your details and choose a future time."
    with con:
        con.execute("begin immediate")
        saved = dict(con.execute("select kind, value from state where company='otml'").fetchall())
        records = json.loads(saved.get("records", "[]"))
        limit = str(json.loads(saved.get("settings", "{}")).get("operations", {}).get("Jobs per slot", "4"))
        limit = int(limit) if limit.isdigit() else 4
        if sum(r.get("due") == str(day) and r.get("slot") == form["time"] for r in records) >= limit:
            return 409, "That time is full. Please choose another."
        number = 1 + max([1043] + [int(r["id"].split("-")[1]) for r in records])
        records.insert(0, {
            "id": f"OTM-{number}", "name": name, "phone": phone, "address": address, "area": form["area"],
            "service": form["service"], "qty": qty, "stage": 0, "paid": False, "source": "Website",
            "time": form["time"] if day == date.today() else f"{day} {form['time']}",
            "slot": form["time"], "due": str(day), "next": "Collect laundry", "created": int(time.time() * 1000)})
        con.execute("""insert into state values('otml','records',?,1) on conflict(company, kind)
                       do update set value=excluded.value, version=version+1""", (json.dumps(records),))
        con.execute("insert into audit values(?,?,?,?)", (time.time(), "public", "otml", f"booked OTM-{number}"))
    SEEN[sender] = recent + [time.time()]
    return 200, f"Booked. Your reference is OTM-{number}."
