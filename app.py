class DemoApp:
    def __init__(self):
        self.logged_user = None

    def login(self, username: str, password: str):
        if username == "demo" and password == "pass123":
            self.logged_user = username
            return "/profile"
        return "/login?error=1"

    def logout(self):
        self.logged_user = None

    def render(self, path: str):
        clean_path = path.split("?")[0]
        if clean_path == "/":
            dom = {
                "home-title": {"text": "Welcome to Demo App", "kind": "text"},
                "home-subtitle": {"text": "Simple app for Selenium POM tests", "kind": "text"},
            }
            if self.logged_user:
                dom["profile-link"] = {"text": "Go to profile", "kind": "link", "href": "/profile"}
                dom["logout-link"] = {"text": "Logout", "kind": "link", "href": "/logout"}
            else:
                dom["login-link"] = {"text": "Login", "kind": "link", "href": "/login"}
            return dom

        if clean_path == "/login":
            error_text = "Invalid credentials" if "error=1" in path else ""
            return {
                "login-title": {"text": "Login Page", "kind": "text"},
                "username": {"text": "", "kind": "input"},
                "password": {"text": "", "kind": "input"},
                "submit-login": {"text": "Sign in", "kind": "submit"},
                "login-error": {"text": error_text, "kind": "text"},
                "home-link": {"text": "Back Home", "kind": "link", "href": "/"},
            }

        if clean_path == "/profile":
            if not self.logged_user:
                return self.render("/login")
            return {
                "profile-title": {"text": "Profile Page", "kind": "text"},
                "profile-name": {"text": f"Hello, {self.logged_user}!", "kind": "text"},
                "home-link": {"text": "Home", "kind": "link", "href": "/"},
                "logout-link": {"text": "Logout", "kind": "link", "href": "/logout"},
            }

        if clean_path == "/logout":
            self.logout()
            return self.render("/")

        return {}
