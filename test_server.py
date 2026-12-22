"""python -m unittest test_server -v"""
import os, tempfile, threading, time, unittest, urllib.error, urllib.parse, urllib.request
from http.server import ThreadingHTTPServer

os.environ["ACP_DB"] = os.path.join(tempfile.mkdtemp(), "test.db")
import server


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        server.Handler.log_message = lambda *args: None
        cls.httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.httpd.server_port}"
        con = server.db()
        cls.secrets = {role: server.add_user(con, f"{role}@x.co", "otml", role, "long-test-password")
                       for role in ("Owner", "Driver")}
        con.close()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()

    def call(self, method, path, data=None, cookie=""):
        request = urllib.request.Request(self.url + path, data=data, method=method,
                                         headers={"Cookie": cookie, "X-ACP": "1"})
        try:
            response = urllib.request.build_opener(NoRedirect).open(request)
        except urllib.error.HTTPError as error:
            response = error
        with response:
            return response.status, response.headers

    def sign_in(self, role, company="otml"):
        form = {"company": company, "email": f"{role}@x.co", "password": "long-test-password",
                "code": server.totp(self.secrets[role], int(time.time() // 30))}
        status, headers = self.call("POST", "/login", urllib.parse.urlencode(form).encode())
        return status, (headers["Set-Cookie"] or "").split(";")[0]

    def test_public_booking(self):
        day = time.strftime("%Y-%m-%d", time.localtime(time.time() + 3 * 86400))
        form = {"name": "Test", "phone": "0820000000", "address": "1 Test Road", "area": "Sandton",
                "service": "wash", "qty": "9", "date": day, "time": "10:00", "agree": "on"}
        self.assertEqual(self.call("GET", "/book")[0], 200)
        self.assertEqual(self.call("POST", "/book", urllib.parse.urlencode(form).encode())[0], 200)
        form["area"] = "Elsewhere"
        self.assertEqual(self.call("POST", "/book", urllib.parse.urlencode(form).encode())[0], 400)

    def test_access_rules(self):
        self.assertEqual(self.call("GET", "/api/otml")[0], 303)
        self.assertEqual(self.sign_in("Owner", "afro")[0], 401)  # other business
        _, owner = self.sign_in("Owner")
        _, driver = self.sign_in("Driver")
        records = b'{"version": 0, "value": []}'
        self.assertEqual(self.call("PUT", "/api/otml/records", records, driver)[0], 403)
        self.assertEqual(self.call("PUT", "/api/otml/records", records, owner)[0], 200)
        self.assertEqual(self.call("PUT", "/api/otml/records", records, owner)[0], 409)  # stale
        self.assertEqual(self.call("GET", "/api/afro", cookie=owner)[0], 403)


if __name__ == "__main__":
    unittest.main()
