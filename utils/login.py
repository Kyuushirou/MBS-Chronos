import time
from Elements.djangologin import DjangoLoginPageFields, DjangoLoginPageButtons
from Elements.djangomain import DjangoMainButtons
from utils.load_users import get_user_credentials

def login(driver, user_key):
    """Log in using credentials from users.json"""
    email, password = get_user_credentials(user_key)

    driver.get("https://chronos.mgenesis.com/admin/login/?next=/admin/login")
    driver.maximize_window()

    login_fields = DjangoLoginPageFields(driver)
    login_buttons = DjangoLoginPageButtons(driver)
    main_buttons = DjangoMainButtons(driver)

    login_fields.Email.send_keys(email)
    login_fields.Password.send_keys(password)
    login_buttons.LogIn.click()

    time.sleep(1)
    main_buttons.ViewSite.click()
    time.sleep(2)