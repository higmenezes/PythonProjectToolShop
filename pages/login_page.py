

class LoginPage():
    def __init__(self, page):
        self.page = page
        self.email_input = page.locator("[data-test=\"email\"]")
        self.password_input = page.locator("[data-test=\"password\"]")
        self.login_button = page.locator("[data-test=\"login-submit\"]")

    def open_login(self):
        self.page.goto("/auth/login")

    def fill_credentials(self, email, password):
        self.email_input.fill(email)
        self.password_input.fill(password)