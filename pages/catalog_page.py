

class CatalogPage():
    def __init__(self, page):
        self.page = page
        self.search_input = page.locator("[data-test=\"search-query\"]")
        self.search_button = page.locator("[data-test=\"search-submit\"]")
        self.product_card = page.locator('[data-test^="product-"]:visible .card-body')
        self.product_card_price = page.locator('[data-test^="product-"]:visible .card-footer').locator("[data-test='product-price']")
        self.sort_select = page.locator("[data-test=\"sort\"]")

    def open_home(self):
        self.page.goto("")
        self.page.wait_for_timeout(1000)

    def search_for(self, term):
        self.search_input.fill(term)
        self.search_button.click()
        self.page.wait_for_timeout(1000)

    def filter_by_category(self, category):
        self.page.get_by_role("checkbox", name=category).check()