from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

#Test-Case-8: Complete checkout and validate order

def test_checkout(page):
    LoginPage(page).login("standard_user", "secret_sauce")
    InventoryPage(page).get_random_products(2)
    page.locator(".shopping_cart_link").click()
    checkout = CheckoutPage(page)
    msg = checkout.checkout("John", "Doe", "12345")
    assert "THANK YOU" in msg.upper()