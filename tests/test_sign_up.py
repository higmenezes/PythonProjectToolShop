from pages.sign_up_page import SignUpPage
from playwright.sync_api import expect
from conftest import VALID_POSTAL_CODE, unique_email


def test_sign_up_with_valid_data(page):
    sign_up_page = SignUpPage(page)
    sign_up_page.open_sign_up()
    sign_up_page.fill_sign_up_form(first_name='Higtest', last_name='Testing', birth_date='2000-06-25',
                                      country='Brazil', postal_code=VALID_POSTAL_CODE, house_number='124', street='Avenida Atlântica',
                                      city='Rio de Janeiro',
                                      state='RJ', phone='21567846845', email=unique_email(), password='1HgJx2d45#')
    sign_up_page.register_button.click()
    expect(page.get_by_role("heading", name="Login")).to_be_visible()

def test_sign_up_with_existing_email(page, new_user):
    sign_up_page = SignUpPage(page)
    sign_up_page.open_sign_up()
    sign_up_page.fill_sign_up_form(first_name='Higtest', last_name='Testing', birth_date='2000-06-25',
                                      country='Brazil', postal_code=VALID_POSTAL_CODE, house_number='124', street='Avenida Atlântica',
                                      city='Rio de Janeiro',
                                      state='RJ', phone='21567846845', email=new_user["email"], password='1HgJxd45#')
    sign_up_page.register_button.click()
    expect(page.get_by_text("A customer with this email address already exists.")).to_be_visible()

def test_sign_up_with_empty_required_fields(page):
    sign_up_page = SignUpPage(page)
    sign_up_page.open_sign_up()
    sign_up_page.fill_sign_up_form(first_name='Higtest')
    sign_up_page.register_button.click()
    expect(page.get_by_text("Phone is required.")).to_be_visible()
