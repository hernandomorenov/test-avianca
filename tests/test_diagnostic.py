import pytest
import allure
from selenium.webdriver.common.by import By
from utils.config import Config
import time

@pytest.mark.diagnostic
class TestDiagnostic:
    """Diagnostic tests to verify the test environment"""
    
    @allure.feature("Diagnostic")
    @allure.story("Verify browser and driver setup")
    def test_browser_setup(self, setup):
        driver = setup['driver']
        
        print(f"🔍 Browser: {Config.BROWSER}")
        print(f"🔍 Headless: {Config.HEADLESS}")
        print(f"🔍 Current URL: {driver.current_url}")
        print(f"🔍 Page Title: {driver.title}")
        print(f"🔍 Window Size: {driver.get_window_size()}")
        
        # Verify basic browser capabilities
        assert driver is not None, "Driver should be initialized"
        assert driver.current_url.startswith(('http://', 'https://')), "Should have a valid URL"
        
        # Take a screenshot
        driver.save_screenshot("reports/screenshots/diagnostic_setup.png")
        
        # Test basic page interaction
        try:
            body = driver.find_element(By.TAG_NAME, "body")
            assert body is not None, "Should find body element"
            print("✅ Basic page interaction successful")
        except Exception as e:
            pytest.fail(f"Basic page interaction failed: {e}")
    
    @allure.feature("Diagnostic")
    @allure.story("Verify website accessibility")
    def test_website_accessibility(self, setup):
        driver = setup['driver']
        
        # Test if we can interact with common elements
        try:
            # Try to find common HTML elements
            elements_found = 0
            common_selectors = [
                "input", "button", "a", "div", "form", "select"
            ]
            
            for selector in common_selectors:
                elements = driver.find_elements(By.TAG_NAME, selector)
                if elements:
                    elements_found += len(elements)
                    print(f"✅ Found {len(elements)} {selector} elements")
            
            assert elements_found > 0, "Should find at least some HTML elements"
            print(f"✅ Total elements found: {elements_found}")
            
        except Exception as e:
            pytest.fail(f"Website accessibility test failed: {e}")