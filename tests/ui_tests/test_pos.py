import pytest
import allure
from pages.booking_flow.home_page import HomePage
from utils.config import Config

@pytest.mark.pos
@pytest.mark.regression
class TestPOS:
    @allure.feature("POS")
    @allure.story("Verify POS country change functionality")
    @allure.severity(allure.severity_level.NORMAL)
    def test_pos_change(self, setup):
        driver = setup['driver']
        db = setup['db']
        
        home_page = HomePage(driver)
        
        pos_countries = ["spain", "chile", "other"]
        pos_results = []
        
        for pos in pos_countries:
            with allure.step(f"Change POS to {pos}"):
                home_page.select_pos(pos)
                
                # Get current POS and verify
                current_pos = home_page.get_current_pos()
                pos_results.append({
                    "expected": pos,
                    "actual": current_pos,
                    "success": pos.lower() in current_pos.lower()
                })
                
                # Take screenshot for each POS
                home_page.take_screenshot(f"pos_{pos}")
                
                # Verify POS change was successful
                assert pos.lower() in current_pos.lower(), f"POS should be {pos}, but got {current_pos}"
        
        # Attach POS change results to report
        results_text = "\n".join([f"{r['expected']}: {r['success']}" for r in pos_results])
        allure.attach(results_text, name="POS Change Results", attachment_type=allure.attachment_type.TEXT)
        
        # Save result to database
        db.insert_result(
            test_name="test_pos_change",
            status="PASS",
            browser=Config.BROWSER,
            url=Config.BASE_URL_1,
            execution_time="N/A"
        )