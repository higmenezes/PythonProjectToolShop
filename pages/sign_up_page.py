

class SignUpPage():
    def __init__(self, page):
        self.page = page
        self.first_name_input = page.get_by_placeholder("First name *")
        self.last_name_input = page.get_by_placeholder("Your last name *")
        self.birth_date_input = page.get_by_placeholder("YYYY-MM-DD")
        self.country_select = page.locator('[data-test="country"]')
        self.postal_code_input = page.get_by_placeholder("Your Postcode *")
        self.house_number_input = page.get_by_placeholder("e.g. 42 *")
        self.street_input = page.get_by_placeholder("Your Street *")
        self.city_input = page.get_by_placeholder("Your City *")
        self.state_input = page.get_by_placeholder("Your State *")
        self.phone_input = page.get_by_placeholder("Your phone *")
        self.email_input = page.get_by_placeholder("Your email *")
        self.password_input = page.get_by_placeholder("Your password")
        self.register_button = page.get_by_role("button", name="Register")
        self.register_error_alert = page.locator('[data-test="register-error"]')

    def open_sign_up(self):
        self.page.goto("/auth/register")

    def fill_sign_up_form(self, first_name=None, last_name=None, birth_date=None,
                           country=None, postal_code=None, house_number=None, street=None, city=None, state=None,
                           phone=None, email=None, password=None):
        if first_name:
            self.first_name_input.fill(first_name)
        if last_name:
            self.last_name_input.fill(last_name)
        if birth_date:
            self.birth_date_input.fill(birth_date)
        if country:
            self.country_select.select_option(country)
        if postal_code:
            self.postal_code_input.fill(postal_code)
        if house_number:
            self.house_number_input.fill(house_number)
        if street:
            self.street_input.fill(street)
        if city:
            self.city_input.fill(city)
        if state:
            self.state_input.fill(state)
        if phone:
            self.phone_input.fill(phone)
        if email:
            self.email_input.fill(email)
        if password:
            self.password_input.fill(password)
