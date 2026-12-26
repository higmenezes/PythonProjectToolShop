from pages.cart_page import CartPage

class CheckoutPage(CartPage):
    def __init__(self, page):
        super().__init__(page)
        self.page = page
        self.proceed_to_checkout_button = page.locator("[data-test=\"proceed-1\"]")
        self.confirm_login_button = page.locator("[data-test=\"proceed-2\"]")
        self.proceed_to_payment_button = page.locator("[data-test=\"proceed-3\"]")
        self.checkout_email_input = page.locator("[data-test=\"email\"]")
        self.checkout_password_input = page.locator("[data-test=\"password\"]")
        self.checkout_login_button = page.locator("[data-test=\"login-submit\"]")
        self.register_link = page.locator("[data-test=\"register-link\"]")
        self.billing_country_select = page.locator("[data-test=\"country\"]")
        self.billing_postal_code_input = page.locator("[data-test=\"postal_code\"]")
        self.billing_house_number_input = page.locator("[data-test=\"house_number\"]")
        self.billing_street_input = page.locator("[data-test=\"street\"]")
        self.billing_city_input = page.locator("[data-test=\"city\"]")
        self.billing_state_input = page.locator("[data-test=\"state\"]")
        self.payment_method_select = page.locator("[data-test=\"payment-method\"]")
        self.finish_button = page.locator("[data-test=\"finish\"]")
        self.payment_success_message = page.locator("[data-test=\"payment-success-message\"]")

    def proceed_to_checkout(self):
        self.proceed_to_checkout_button.click()
        self.page.wait_for_timeout(1000)

    def confirm_login(self):
        self.confirm_login_button.click()
        self.page.wait_for_timeout(1000)

    def fill_billing_address(self, country, postal_code, house_number, street, city, state):
        if country:
            self.billing_country_select.select_option(label=country)
        if postal_code:
            self.billing_postal_code_input.fill(postal_code)
        if house_number:
            self.billing_house_number_input.fill(house_number)
        if street:
            self.billing_street_input.fill(street)
        if city:
            self.billing_city_input.fill(city)
        if state:
            self.billing_state_input.fill(state)
        self.page.wait_for_timeout(500)

    def proceed_to_payment(self):
        self.proceed_to_payment_button.click()
        self.page.wait_for_timeout(1000)

    def select_payment_method(self, method):
        self.payment_method_select.select_option(label=method)
        self.page.wait_for_timeout(500)

    def finish_order(self):
        self.finish_button.click()
        self.page.wait_for_timeout(1500)
