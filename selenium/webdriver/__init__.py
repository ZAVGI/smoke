from urllib.parse import urlparse

from app import DemoApp


class Element:
    def __init__(self, driver, element_id, data):
        self.driver = driver
        self.element_id = element_id
        self.data = data

    @property
    def text(self):
        return self.data.get("text", "")

    def is_displayed(self):
        return self.data.get("visible", True)

    def click(self):
        kind = self.data.get("kind")
        if kind == "link":
            self.driver.get(self.driver.base_url + self.data["href"])
        elif kind == "submit":
            self.driver._submit_login()

    def clear(self):
        self.driver._inputs[self.element_id] = ""

    def send_keys(self, value):
        self.driver._inputs[self.element_id] = value


class Chrome:
    def __init__(self, options=None):
        self.base_url = "http://127.0.0.1"
        self.current_url = self.base_url + "/"
        self._app = DemoApp()
        self._dom = {}
        self._inputs = {}

    def get(self, url):
        parsed = urlparse(url)
        path = parsed.path or "/"
        route = path + (f"?{parsed.query}" if parsed.query else "")
        self._dom = self._app.render(route)
        if path == "/logout":
            self.current_url = self.base_url + "/"
        elif path == "/login" and parsed.query == "error=1":
            self.current_url = self.base_url + "/login"
        else:
            self.current_url = self.base_url + path

    def find_element(self, by, value):
        if by != "id" or value not in self._dom:
            raise KeyError(f"Element not found: {by}={value}")
        return Element(self, value, self._dom[value])

    def _submit_login(self):
        username = self._inputs.get("username", "")
        password = self._inputs.get("password", "")
        path = self._app.login(username, password)
        self.get(self.base_url + path)

    def quit(self):
        return None
