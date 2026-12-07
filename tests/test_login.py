from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class TestLogin:
    def test_valid_login_redirects_to_products_page(self, driver, login_page):
        login_page.login("standard_user", "secret_sauce")
        WebDriverWait(driver, 10).until(EC.url_contains("/inventory.html"))

        assert login_page.is_products_page_displayed(), \
            "Products page should be displayed after successful login"
        assert "/inventory.html" in driver.current_url, \
            f"URL should contain /inventory.html, actual: {driver.current_url}"

    def test_invalid_credentials_shows_error_message(self, login_page):
        login_page.login("standard_user", "wrong_password")

        assert login_page.is_error_message_displayed(), "Error message should be displayed"
        error = login_page.get_error_message()
        assert "Username and password do not match" in error, \
            f"Unexpected error message: {error}"
        assert not login_page.is_products_page_displayed(), \
            "Products page must not be displayed"

    def test_empty_password_shows_password_required_error(self, login_page):
        login_page.login("standard_user", "")

        assert login_page.is_error_message_displayed(), "Error message should be displayed"
        error = login_page.get_error_message()
        assert "Password is required" in error, \
            f"Unexpected error message: {error}"

    def test_locked_out_user_shows_locked_out_error(self, login_page):
        login_page.login("locked_out_user", "secret_sauce")

        assert login_page.is_error_message_displayed(), "Error message should be displayed"
        error = login_page.get_error_message()
        assert "locked out" in error, \
            f"Unexpected error message: {error}"
