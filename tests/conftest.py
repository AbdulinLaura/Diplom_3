import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


@pytest.fixture
def driver():
    browser = (os.environ.get("TEST_BROWSER") or "chrome").lower()
    if browser == "firefox":
        opts = FirefoxOptions()
        drv = webdriver.Firefox(options=opts)
    else:
        opts = ChromeOptions()
        drv = webdriver.Chrome(options=opts)

    drv.maximize_window()
    yield drv
    drv.quit()
