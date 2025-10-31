import pytest
import allure
from selenium.webdriver.common.by import By
from utils.config import Config

@pytest.mark.smoke
class TestSmoke:
    """Simple smoke tests to verify the framework is working"""
    
    @allure.feature("Smoke Test")
    @allure.story("Verify browser can open the website")
    def test_website_opens(self, setup):
        driver = setup['driver']
        
        # Check if title contains expected text
        title = driver.title
        allure.attach(f"Page title: {title}", name="Page Info", attachment_type=allure.attachment_type.TEXT)
        
        # Simple assertion - just check that we got a page
        assert driver.current_url is not None, "Should have a current URL"
        assert Config.BASE_URL_1 in driver.current_url, f"Should be on {Config.BASE_URL_1}"
        print(f"✅ Successfully opened: {driver.current_url}")
    
    @allure.feature("Smoke Test")
    @allure.story("Verify basic selenium functionality")
    def test_basic_selenium(self, setup):
        driver = setup['driver']
        
        # Try to find any element on the page
        try:
            body = driver.find_element(By.TAG_NAME, "body")
            assert body is not None, "Should find body element"
            print("✅ Basic Selenium functionality working")
        except Exception as e:
            pytest.fail(f"Basic Selenium test failed: {e}")