class CartPage:
    def __init__(self, page):
        self.page = page
        self.cart_items = page.locator(".cart_item")

    def get_cart_details(self):
        # Use .all() to get a list of locators
        items = self.cart_items.all()
        return [
            (
                i.locator(".inventory_item_name").inner_text(),
                i.locator(".inventory_item_price").inner_text()
            )
            for i in items
        ]