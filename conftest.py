import os
import time
import base64
import pytest_html
from slugify import slugify
from pathlib import Path

from playwright.sync_api import sync_playwright
import pytest

from pages.sign_up_page import SignUpPage
from pages.login_page import LoginPage

DEFAULT_PASSWORD = "1HgJx2d45#"
VALID_POSTAL_CODE = "20040-020"


def unique_email(prefix="higtest"):
    return f"{prefix}{int(time.time() * 1000)}@test.com"


HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
SCREENSHOTS_DIR = Path("relatorio/screenshots")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Store each phase's report on the item so the `page` fixture can tell whether the test failed.
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"outcome_{report.when}", report)


@pytest.fixture(scope="session")
def chromium_browser(request):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=HEADLESS,
            args=["--disable-blink-features=AutomationControlled"],
        )
        yield browser
        browser.close()

@pytest.fixture
def page(chromium_browser, request):
    options = {"base_url": "https://practicesoftwaretesting.com/"}
    if HEADLESS:
        # The default headless user agent contains "HeadlessChrome", which makes the site's
        # Cloudflare block or challenge the browser (mostly when running from CI).
        options["user_agent"] = (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            f"(KHTML, like Gecko) Chrome/{chromium_browser.version} Safari/537.36"
        )
        options["viewport"] = {"width": 1920, "height": 1080}
    context = chromium_browser.new_context(**options)
    new_page = context.new_page()
    yield new_page
    outcome = getattr(request.node, "outcome_call", None)
    if outcome is not None and outcome.failed:
        SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
        new_page.screenshot(path=SCREENSHOTS_DIR / f"{request.node.name}.png", full_page=True)
        print(f"URL: {new_page.url} | Title: {new_page.title()}")
    context.close()


@pytest.fixture
def new_user(page):
    """Register a user with a unique email and return its credentials, without logging in."""
    email = unique_email()
    sign_up_page = SignUpPage(page)
    sign_up_page.open_sign_up()
    sign_up_page.fill_sign_up_form(first_name='Hig', last_name='Teste', birth_date='2000-06-25',
                                      country='Brazil', postal_code=VALID_POSTAL_CODE, house_number='124', street='Avenida Atlântica',
                                      city='Rio de Janeiro',
                                      state='RJ', phone='21567846845', email=email, password=DEFAULT_PASSWORD)
    sign_up_page.register_button.click()
    page.wait_for_timeout(1000)
    return {"email": email, "password": DEFAULT_PASSWORD}


@pytest.fixture
def logged_in_user(page, new_user):
    """Register a new user and log in with its credentials."""
    login_page = LoginPage(page)
    login_page.open_login()
    login_page.fill_credentials(email=new_user["email"], password=new_user["password"])
    login_page.login_button.click()
    page.wait_for_timeout(1000)
    return new_user

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"outcome_{report.when}", report)

    if report.when == "call" and report.failed and not hasattr(report, "wasxfail"):
        page = item.funcargs.get("page")
        if page:
            SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
            screenshot_path = SCREENSHOTS_DIR / f"{slugify(item.nodeid)}.png"
            png = page.screenshot(path=screenshot_path, full_page=True)
            extras = getattr(report, "extras", [])
            extras.append(pytest_html.extras.png(base64.b64encode(png).decode()))
            report.extras = extras