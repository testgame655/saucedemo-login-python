"""
Slow-motion demo of the automated login test.

Run it to visually watch each step (open page -> type credentials slowly ->
click login -> land on products page -> assertions). Not part of the
test suite — for interview/demo purposes only.

Usage:
    python demo_login_slow.py
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage

DRIVER_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "drivers", "msedgedriver.exe"
)

PAUSE = 5          # seconds each screen stays visible
TYPE_DELAY = 0.4   # seconds between characters while typing


def type_slowly(driver, locator, text):
    """Type text character-by-character so the demo is visible."""
    element = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(locator)
    )
    for char in text:
        element.send_keys(char)
        time.sleep(TYPE_DELAY)


def main():
    options = Options()
    options.add_argument("--start-maximized")

    if os.path.exists(DRIVER_PATH):
        service = webdriver.EdgeService(executable_path=DRIVER_PATH)
        driver = webdriver.Edge(service=service, options=options)
    else:
        driver = webdriver.Edge(options=options)

    try:
        page = LoginPage(driver)

        print("Step 1: Opening SauceDemo login page...")
        page.open()
        time.sleep(PAUSE)

        print("Step 2: Typing username 'standard_user' (slow motion)...")
        type_slowly(driver, page.USERNAME_FIELD, "standard_user")
        time.sleep(PAUSE)

        print("Step 3: Typing password 'secret_sauce' (slow motion)...")
        type_slowly(driver, page.PASSWORD_FIELD, "secret_sauce")
        time.sleep(PAUSE)

        print("Step 4: Clicking Login...")
        page.click_login()
        time.sleep(PAUSE)

        print("Step 5: Checking assertions...")
        products_shown = page.is_products_page_displayed()
        url_ok = "/inventory.html" in driver.current_url
        print(f"  Products page displayed       : {products_shown}")
        print(f"  URL contains /inventory.html  : {url_ok}")
        time.sleep(PAUSE)

        if products_shown and url_ok:
            print("RESULT: PASS - redirected to products page")
        else:
            print("RESULT: FAIL")
            sys.exit(1)
    finally:
        print("Closing browser...")
        driver.quit()


if __name__ == "__main__":
    main()
