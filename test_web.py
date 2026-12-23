import unittest
from threading import Thread
from http.server import ThreadingHTTPServer
from urllib.request import urlopen, Request
from urllib.parse import urlencode
from app import Handler, SAMPLE

class WebTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def fetch(self, path="/", data=None):
        request = Request(self.base + path, data=urlencode(data).encode() if data is not None else None)
        with urlopen(request, timeout=5) as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(response.headers["Cache-Control"], "no-store")
            return response.read().decode()

    def test_initial_form(self):
        html = self.fetch()
        self.assertIn('name="income"', html)
        for name in SAMPLE:
            self.assertIn(f'name="{name}"', html)
        self.assertIn("Choose your result", html)
    def test_sample(self):
        html = self.fetch("/sample")
        self.assertIn("$1,100.00", html)
        self.assertIn("Within budget", html)
    def test_expenses_selection(self):
        html = self.fetch("/calculate", {**SAMPLE, "selection": "expenses"})
        self.assertIn("Total monthly expenses", html)
        self.assertIn("$2,900.00", html)
    def test_over_budget(self):
        html = self.fetch("/calculate", {**SAMPLE, "income": "2400", "selection": "remaining"})
        self.assertIn("-$500.00", html)
        self.assertIn("Over budget", html)
    def test_invalid_and_correction(self):
        invalid = {**SAMPLE, "income": "abc", "groceries": "-100", "selection": "remaining"}
        html = self.fetch("/calculate", invalid)
        self.assertIn("No calculation was made", html)
        self.assertIn('aria-invalid="true"', html)
        corrected = self.fetch("/calculate", {**SAMPLE, "selection": "remaining"})
        self.assertIn("$1,100.00", corrected)
    def test_escaped_input(self):
        html = self.fetch("/calculate", {**SAMPLE, "income": '<script>alert(1)</script>', "selection": "remaining"})
        self.assertIn("&lt;script&gt;", html)
        self.assertNotIn("<script>alert(1)</script>", html)

if __name__ == "__main__":
    unittest.main()
