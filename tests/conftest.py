import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from selenium import webdriver
from selenium.webdriver.edge.options import Options

from pages.login_page import LoginPage

DRIVER_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "drivers",
    "msedgedriver.exe",
)


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    if os.path.exists(DRIVER_PATH):
        service = webdriver.EdgeService(executable_path=DRIVER_PATH)
        drv = webdriver.Edge(service=service, options=options)
    else:
        drv = webdriver.Edge(options=options)
    yield drv
    time.sleep(float(os.getenv("PAUSE", "3")))   # browser band hone se pehle ruko
    drv.quit()


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open()
    return page
