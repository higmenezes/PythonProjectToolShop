from pages.cart_page import CartPage
from playwright.sync_api import expect

def test_cart_add_same_product_twice(page):
    cart_page = CartPage(page)
    cart_page.open_home()
    cart_page.product_card.first.click()
    page.wait_for_timeout(1000)
    cart_page.add_to_cart_button.click()
    page.wait_for_timeout(1000)
    expect(page.get_by_text("Product added to shopping cart.", exact=True)).to_be_visible()
    cart_page.open_cart()
    expect(cart_page.quantity_input).to_have_value("1")
    cart_page.open_home()
    cart_page.product_card.first.click()
    page.wait_for_timeout(1000)
    cart_page.add_to_cart_button.click()
    page.wait_for_timeout(1000)
    expect(page.get_by_text("Product added to shopping cart.", exact=True)).to_be_visible()
    cart_page.open_cart()
    expect(cart_page.quantity_input).to_have_value("2")

def test_cart_update_quantity(page):
    cart_page = CartPage(page)
    cart_page.open_home()
    cart_page.product_card.first.click()
    page.wait_for_timeout(1000)
    cart_page.add_to_cart_button.click()
    page.wait_for_timeout(1000)
    expect(page.get_by_text("Product added to shopping cart.", exact=True)).to_be_visible()
    cart_page.open_cart()
    expect(cart_page.quantity_input).to_have_value("1")
    cart_page.quantity_input.fill("5")
    cart_page.quantity_input.press("Tab")
    expect(page.get_by_text("Product quantity updated.", exact=True)).to_be_visible()
    unit_price_value = cart_page.unit_price.text_content()
    unit_price_value = float(unit_price_value.replace("$", ""))
    line_total_value = float(cart_page.line_total.text_content().replace("$", ""))
    assert line_total_value == unit_price_value*5, "Line total differs from unit price multiplied by quantity"

def test_cart_remove_product(page):
    cart_page = CartPage(page)
    cart_page.open_home()
    cart_page.product_card.first.click()
    page.wait_for_timeout(1000)
    cart_page.add_to_cart_button.click()
    page.wait_for_timeout(1000)
    expect(page.get_by_text("Product added to shopping cart.", exact=True)).to_be_visible()
    cart_page.open_home()
    cart_page.product_card.nth(1).click()
    page.wait_for_timeout(1000)
    cart_page.add_to_cart_button.click()
    page.wait_for_timeout(1000)
    expect(page.get_by_text("Product added to shopping cart.", exact=True)).to_be_visible()
    cart_page.open_cart()
    expect(cart_page.unit_price).to_have_count(2)
    page.locator(".btn-danger").nth(1).click()
    expect(page.get_by_text("Product deleted.", exact=True)).to_be_visible()
    expect(cart_page.unit_price).to_have_count(1)

def test_cart_empty_state(page):
    cart_page = CartPage(page)
    cart_page.open_cart()
    expect(page.get_by_text("Quantity" )).not_to_be_visible()
    expect(page.get_by_text("Price" )).not_to_be_visible()
    expect(page.get_by_text("Total" )).not_to_be_visible()
    expect(page.get_by_text("Proceed to checkout" )).not_to_be_visible()





