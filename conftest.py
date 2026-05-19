import pytest
from utils.login_user import get_driver

@pytest.fixture
def driver():
    driver = get_driver()
    yield driver
    driver.quit()