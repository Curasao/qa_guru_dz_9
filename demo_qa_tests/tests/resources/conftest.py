import inspect
import pytest
from selene import browser

def pytest_configure(config):
    def log_on_failure(error):
        current_method = inspect.stack()[2].function
        print(f"\n❌ Failed step: {current_method} — {error}")

    browser.config.hook_wait_failure = log_on_failure



@pytest.fixture(scope='function')
def setup_browser():


    # Базовые настройки Selene
    browser.config.driver_name = 'chrome'
    browser.config.base_url = 'https://demoqa.com'
    browser.config.timeout = 10
    browser.config.window_width = 1920
    browser.config.window_height = 1080
    browser.config.type_by_js = False
    browser.config.hold_browser_open = False
    yield browser

    browser.quit()