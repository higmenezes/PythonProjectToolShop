from pages.catalog_page import CatalogPage

class CartPage(CatalogPage):
    def __init__(self, page):
        super().__init__(page)
        self.page = page
        self.add_to_cart_button = page.locator("[data-test=\"add-to-cart\"]")
        self.quantity_input = page.locator("[data-test=\"product-quantity\"]")
        self.line_total = page.locator("[data-test=\"line-price\"]")
        self.cart_total = page.locator("[data-test=\"cart-total\"]")
        self.unit_price = page.locator("[data-test=\"product-price\"]")


    def open_cart(self):
        self.page.goto("checkout")
        self.page.wait_for_timeout(1000)