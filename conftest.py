import pytest
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pathlib import Path

@pytest.fixture
def driver():
    # Set the download directory
    downloads_path = str(Path.home() / "Downloads")

    # Configure Chrome options
    chrome_options = Options()
    chrome_options.add_argument("--ignore-certificate-errors")  # Ignore SSL certificate errors
    chrome_options.add_argument("--allow-insecure-localhost")   # Allow insecure localhost
    chrome_options.add_argument("--allow-running-insecure-content")  # Allow insecure content
    chrome_options.add_argument("disable-web-security")
    #chrome_options.add_argument("--unsafely-treat-insecure-origin-as-secure=http://35.198.251.75:8001")
    chrome_options.add_experimental_option("prefs", {
        "download.default_directory": downloads_path,  # Set download directory
        "download.prompt_for_download": False,          # Disable the download prompt
        "download.directory_upgrade": True,             # Allow overwriting files
        "safebrowsing.enabled": True                     # Enable safe browsing
    })
    

    # Setup: Create a new instance of the Chrome driver
    driver = webdriver.Chrome(options=chrome_options)
    yield driver  # This will allow the tests to use the driver
    driver.quit()  # Cleanup: Quit the driver after tests are done

@pytest.fixture(scope="session")
def session_driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to capture screenshot on test failure.
    """
    outcome = yield
    result = outcome.get_result()

    if result.when == "call" and result.failed:
        driver = item.funcargs.get("driver")
        if driver:
            # Ensure screenshots folder exists
            screenshots_dir = os.path.join(os.getcwd(), "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)

            # File name with timestamp and test name
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_file = os.path.join(screenshots_dir, f"{item.name}_{timestamp}.png")
            
            # Take screenshot
            driver.save_screenshot(screenshot_file)
            print(f"❌ Test '{item.name}' failed. Screenshot saved in 'screenshots/{item.name}_{timestamp}.png'")
            
            # Attach to Allure report if Allure is installed
            try:
                import allure
                allure.attach.file(screenshot_file, attachment_type=allure.attachment_type.PNG)
            except ImportError:
                pass