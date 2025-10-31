import pytest
import allure
from pages.booking_flow.home_page import HomePage
from utils.config import Config

@pytest.mark.navigation
@pytest.mark.regression
class TestHeader:
    @allure.feature("Navigation")
    @allure.story("Verify header navigation links")
    @allure.severity(allure.severity_level.NORMAL)
    def test_header_navigation(self, setup):
        driver = setup['driver']
        db = setup['db']
        
        home_page = HomePage(driver)
        
        # Test different header links
        header_links = ["Home", "Flights", "Services"]  # Example links
        
        for link in header_links[:3]:  # Test 3 links as required
            with allure.step(f"Click header link: {link}"):
                try:
                    original_url = driver.current_url
                    home_page.click_header_link(link)
                    
                    # Wait for page load
                    driver.implicitly_wait(5)
                    
                    new_url = driver.current_url
                    
                    # Verify URL changed
                    assert new_url != original_url, f"URL should change after clicking {link}"
                    assert driver.current_url is not None, "Should have a valid URL"
                    
                    home_page.take_screenshot(f"header_{link}")
                    
                    # Navigate back to home for next test
                    driver.back()
                    driver.implicitly_wait(5)
                    
                except Exception as e:
                    pytest.fail(f"Header navigation failed for {link}: {e}")
        
        # Save result to database
        db.insert_result(
            test_name="test_header_navigation",
            status="PASS",
            browser=Config.BROWSER,
            url=Config.BASE_URL_1,
            execution_time="N/A"
        )