import random

class InventoryPage:
    def __init__(self, page):
        self.page = page
        self.cart_icon = page.locator(".shopping_cart_link")
        self.products = page.locator(".inventory_item")

    def get_random_products(self, count=4):
        items = self.products.all()
        selected = random.sample(items, count)
        return [(i.locator(".inventory_item_name").inner_text(),
                 i.locator(".inventory_item_price").inner_text(),
                 i.locator("button").click()) for i in selected]

    def sort_products(self, option):
        self.page.locator(".product_sort_container").select_option(option)