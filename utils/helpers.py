# utils/helpers.py
from selenium.common.exceptions import NoSuchElementException

def safe_find(driver, by, locator, element_name="element"):
    """Try to find an element and provide a readable error if not found."""
    try:
        return driver.find_element(by, locator)
    except NoSuchElementException:
        msg = f"❌ Could not find '{element_name}' using locator: {locator}"
        print(msg)
        # Optionally take a screenshot if driver has been passed
        if hasattr(driver, "save_screenshot"):
            import os
            from datetime import datetime
            os.makedirs("screenshots", exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_path = f"screenshots/{element_name}_{timestamp}.png"
            driver.save_screenshot(file_path)
            print(f"Screenshot saved: {file_path}")
        raise NoSuchElementException(msg)
