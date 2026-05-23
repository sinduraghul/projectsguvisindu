from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_cart_operations(page):
    LoginPage(page).login("standard_user", "secret_sauce")
    inventory = InventoryPage(page)
    inventory.get_random_products(4)
    page.locator(".shopping_cart_link").click()
    cart = CartPage(page)
    details = cart.get_cart_details()
    assert len(details) == 4