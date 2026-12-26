from pages.checkout_page import CheckoutPage
from playwright.sync_api import expect


def test_checkout_complete_order(page, logged_in_user):
    checkout_page = CheckoutPage(page)
    checkout_page.open_home()
    checkout_page.product_card.first.click()
    page.wait_for_timeout(1000)
    checkout_page.add_to_cart_button.click()
    page.wait_for_timeout(1000)
    expect(page.get_by_text("Product added to shopping cart.", exact=True)).to_be_visible()

    checkout_page.open_cart()
    checkout_page.proceed_to_checkout()
    expect(page.get_by_text("you are already logged in", exact=False)).to_be_visible()
    checkout_page.confirm_login()

    checkout_page.fill_billing_address(country="United States of America (the)", postal_code="10001",
                                              house_number="124", street="5th Avenue", city="New York", state="NY")
    expect(checkout_page.proceed_to_payment_button).to_be_enabled()
    checkout_page.proceed_to_payment()

    checkout_page.select_payment_method("Cash on Delivery")
    checkout_page.finish_order()
    expect(checkout_page.payment_success_message).to_be_visible()
    checkout_page.finish_order()
    expect(page.get_by_text("Thanks for your order!", exact=False)).to_be_visible()


def test_checkout_empty_cart(page, logged_in_user):
    checkout_page = CheckoutPage(page)
    checkout_page.open_cart()
    expect(page.get_by_text("Quantity")).not_to_be_visible()
    expect(page.get_by_text("Price")).not_to_be_visible()
    expect(page.get_by_text("Total")).not_to_be_visible()
    expect(page.get_by_text("Proceed to checkout")).not_to_be_visible()


def test_checkout_incomplete_address(page, logged_in_user):
    checkout_page = CheckoutPage(page)
    checkout_page.open_home()
    checkout_page.product_card.first.click()
    page.wait_for_timeout(1000)
    checkout_page.add_to_cart_button.click()
    page.wait_for_timeout(1000)
    expect(page.get_by_text("Product added to shopping cart.", exact=True)).to_be_visible()

    checkout_page.open_cart()
    checkout_page.proceed_to_checkout()
    checkout_page.confirm_login()

    checkout_page.fill_billing_address(country="United States of America (the)", postal_code="10001",
                                              house_number="", street="5th Avenue", city="New York", state="NY")
    expect(checkout_page.proceed_to_payment_button).to_be_disabled()
    expect(page.get_by_role("heading", name="Billing Address")).to_be_visible()


def test_checkout_as_guest(page):
    checkout_page = CheckoutPage(page)
    checkout_page.open_home()
    checkout_page.product_card.first.click()
    page.wait_for_timeout(1000)
    checkout_page.add_to_cart_button.click()
    page.wait_for_timeout(1000)
    expect(page.get_by_text("Product added to shopping cart.", exact=True)).to_be_visible()

    checkout_page.open_cart()
    checkout_page.proceed_to_checkout()
    expect(checkout_page.checkout_email_input).to_be_visible()
    expect(checkout_page.register_link).to_be_visible()
    expect(checkout_page.billing_country_select).not_to_be_visible()


def test_checkout_summary_matches_cart_items(page, logged_in_user):
    checkout_page = CheckoutPage(page)
    checkout_page.open_home()
    checkout_page.product_card.first.click()
    page.wait_for_timeout(1000)
    checkout_page.add_to_cart_button.click()
    page.wait_for_timeout(1000)
    expect(page.get_by_text("Product added to shopping cart.", exact=True)).to_be_visible()

    checkout_page.open_home()
    checkout_page.product_card.nth(1).click()
    page.wait_for_timeout(1000)
    checkout_page.add_to_cart_button.click()
    page.wait_for_timeout(1000)
    expect(page.get_by_text("Product added to shopping cart.", exact=True)).to_be_visible()

    checkout_page.open_cart()
    expect(checkout_page.unit_price).to_have_count(2)
    unit_prices = [float(p.replace("$", "")) for p in checkout_page.unit_price.all_text_contents()]
    line_totals = [float(p.replace("$", "")) for p in checkout_page.line_total.all_text_contents()]
    expected_total = sum(unit_prices)
    displayed_total = float(checkout_page.cart_total.text_content().replace("$", ""))
    assert unit_prices == line_totals, "Each line total should equal its unit price (quantity 1)"
    assert displayed_total == expected_total, "Cart total does not match the sum of the added items"
