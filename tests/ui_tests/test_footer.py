import pytest
import allure
from pages.booking_flow.home_page import HomePage
from utils.config import Config

@pytest.mark.navigation
@pytest.mark.regression
class TestFooter:
    @allure.feature("Navigation")
    @allure.story("Verify footer navigation links")
    @allure.severity(allure.severity_level.NORMAL)
    def test_footer_navigation(self, setup):
        driver = setup['driver']
        db = setup['db']
        
        home_page = HomePage(driver)
        
        # Test different footer links
        footer_links = ["About", "Contact", "Privacy", "Terms"]  # Example links
        
        for link in footer_links[:4]:  # Test 4 links as required
            with allure.step(f"Click footer link: {link}"):
                try:
                    original_url = driver.current_url
                    home_page.click_footer_link(link)
                    
                    # Wait for page load
                    driver.implicitly_wait(5)
                    
                    new_url = driver.current_url
                    
                    # Verify URL changed
                    assert new_url != original_url, f"URL should change after clicking {link}"
                    assert driver.current_url is not None, "Should have a valid URL"
                    
                    home_page.take_screenshot(f"footer_{link}")
                    
                    # Navigate back to home for next test
                    driver.back()
                    driver.implicitly_wait(5)
                    
                except Exception as e:
                    pytest.fail(f"Footer navigation failed for {link}: {e}")
        
        # Save result to database
        db.insert_result(
            test_name="test_footer_navigation",
            status="PASS",
            browser=Config.BROWSER,
            url=Config.BASE_URL_1,
            execution_time="N/A"
        )