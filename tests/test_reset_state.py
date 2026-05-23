from pages.login_page import LoginPage

#Test-Case-10: Validate "Reset App State" functionality
def test_reset_state(page):
    LoginPage(page).login("standard_user", "secret_sauce")
    page.locator("#react-burger-menu-btn").click()
    page.locator("#reset_sidebar_link").click()
    assert page.locator(".shopping_cart_badge").count() == 0