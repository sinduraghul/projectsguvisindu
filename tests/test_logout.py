from pages.login_page import LoginPage
from pages.common_page import CommonPage

def test_logout(page):
    # Step 1: Login with valid user
    login_page = LoginPage(page)
    login_page.login("standard_user", "secret_sauce")

    # Step 2: Perform logout
    common_page = CommonPage(page)
    common_page.logout()

    # Step 3: Validate logout
    assert "saucedemo.com" in page.url.lower()
    assert page.locator("#login-button").is_visible()