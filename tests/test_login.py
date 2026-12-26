from pages.login_page import LoginPage
from playwright.sync_api import expect

import re

from conftest import page, unique_email

def test_login_with_valid_credentials(page, new_user):
    login_page = LoginPage(page)
    login_page.open_login()
    login_page.fill_credentials(email=new_user["email"], password=new_user["password"])
    login_page.login_button.click()
    expect(page).to_have_url(re.compile(r"/account$"))
    expect(page.get_by_role("heading", name="My account")).to_be_visible()

def test_login_with_wrong_password(page, new_user):
    login_page = LoginPage(page)
    login_page.open_login()
    login_page.fill_credentials(email=new_user["email"], password=new_user["password"] + "wrong")
    login_page.login_button.click()
    expect(page.get_by_text("Invalid email or password")).to_be_visible()

def test_login_with_unknown_email(page):
    login_page = LoginPage(page)
    login_page.open_login()
    login_page.fill_credentials(email=unique_email(prefix="doesnotexist"), password="1HgJx2d45#f")
    login_page.login_button.click()
    expect(page.get_by_text("Invalid email or password")).to_be_visible()

def test_login_with_empty_fields(page):
    login_page = LoginPage(page)
    login_page.open_login()
    login_page.fill_credentials(email="", password="")
    login_page.login_button.click()
    expect(page.get_by_text("Email is required")).to_be_visible()
    expect(page.get_by_text("Password is required")).to_be_visible()
