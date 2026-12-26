from pages.catalog_page import CatalogPage
from playwright.sync_api import expect

def test_catalog_search_existing_product(page):
    catalog_page = CatalogPage(page)
    catalog_page.open_home()
    catalog_page.search_input.fill("hammer")
    catalog_page.search_button.click()
    expect(page.get_by_text("Searched for: hammer")).to_be_visible()
    count = catalog_page.product_card.count()
    assert count > 0, "Count is not greater than zero"
    print(f'Count: {count}')

def test_catalog_search_unknown_term(page):
    catalog_page = CatalogPage(page)
    catalog_page.open_home()
    catalog_page.search_for("hXwrglzd")
    expect(page.get_by_text("Searched for: hXwrglzd")).to_be_visible()
    expect(page.get_by_text("0 products found for 'hXwrglzd'")).to_be_visible()
    expect(page.get_by_text("There are no products found.")).to_be_visible()

def test_catalog_filter_by_category(page):
    catalog_page = CatalogPage(page)
    catalog_page.open_home()
    catalog_page.filter_by_category("Hammer")
    page.wait_for_timeout(2000)
    count = catalog_page.product_card.count()
    print(f'Count: {count}')
    hammer_count = catalog_page.product_card.get_by_text("Hammer").count()
    assert count == hammer_count, "Number of cards differs from the number of cards containing Hammer"
    assert count > 0

def test_catalog_sort_by_price_ascending(page):
    catalog_page = CatalogPage(page)
    catalog_page.open_home()
    catalog_page.sort_select.select_option("price,asc")
    page.wait_for_timeout(2000)
    product_prices = catalog_page.product_card_price.all_text_contents()
    print(product_prices)
    values = [float(price_text.replace('$', '')) for price_text in product_prices]
    print(values)
    for i in range(len(values) - 1):
        if values[i] > values[i + 1]:
            assert False, "The list is not in ascending order"

def test_catalog_list_matches_product_detail(page):
    catalog_page = CatalogPage(page)
    catalog_page.open_home()
    product_name = catalog_page.product_card.locator('[data-test="product-name"]').first.text_content()
    product_price = catalog_page.product_card_price.first.text_content()
    catalog_page.product_card.first.click()
    page.wait_for_timeout(2000)
    print(product_name)
    print(product_price)
    expect(page.get_by_text(product_name).first).to_be_visible()
    expect(page.get_by_text(product_price)).to_be_visible()



