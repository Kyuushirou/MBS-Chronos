from utils.login import login
from Elements.sidebar import *
from Elements.tasknames import *

def test_ID4_08(driver): # View Task Names
    """ID4-08 | User can view Task Names page"""
    
    login(driver, "tass_test_user")

    sbButtons = Sidebar_Buttons(driver)
    taskNameLabel = TaskName_PageLabels(driver)

    sbButtons.TaskManagement.click()
    sbButtons.TaskNames.click()
    assert driver.current_url == 'https://chronos.mgenesis.com/maintenance/task-names'
    assert taskNameLabel.PageTitle.is_displayed()