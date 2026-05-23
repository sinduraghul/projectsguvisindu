from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

#Test-Case-9:Validate sorting functionality on the products page
def test_sorting(page):
    LoginPage(page).login("standard_user", "secret_sauce")
    inventory = InventoryPage(page)
    inventory.sort_products("lohi")
    prices = [float(p.inner_text().replace("$","")) for p in page.locator(".inventory_item_price").all()]
    assert prices == sorted(prices)