import pytest
from pages.login_page import LoginPage

def test_valid_login(page):
    login = LoginPage(page)
    login.login("standard_user", "secret_sauce")
    assert "inventory" in page.url

@pytest.mark.parametrize("user", ["locked_out_user", "problem_user", "performance_glitch_user"])
#Test‑Case‑1: Login with various predefined users
def test_various_users(page, user):
    login = LoginPage(page)
    login.login(user, "secret_sauce")
    assert page.url.endswith("inventory.html") or login.error_msg.is_visible()

#Test‑Case‑2: Login with invalid credentials
def test_invalid_login(page):
    login = LoginPage(page)
    login.login("invalid", "wrong")
    assert login.error_msg.is_visible()