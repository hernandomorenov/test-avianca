import pytest
import allure
from pages.booking_flow.home_page import HomePage
from pages.booking_flow.select_flight_page import SelectFlightPage
from utils.config import Config
import time
import json

@pytest.mark.login
@pytest.mark.regression
class TestCase3:
    @allure.feature("Login")
    @allure.story("Successful login and flight search")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_and_search(self, setup):
        driver = setup['driver']
        db = setup['db']
        
        start_time = time.time()
        
        with allure.step("Step 1: Login with valid credentials"):
            home_page = HomePage(driver)
            home_page.login(Config.TEST_USERNAME, Config.TEST_PASSWORD)
            
            # Verify login success
            assert home_page.is_logged_in(), "User should be logged in successfully"
            home_page.take_screenshot("login_success")
        
        with allure.step("Step 2: Configure search in French"):
            home_page.select_language("french")
            home_page.select_pos("france")
            home_page.select_trip_type("one-way")
            home_page.set_origin_destination("CDG", "BOG")
            home_page.set_passengers(adults=3, youth=3, children=3, infants=3)
            home_page.search_flights()
            
            home_page.take_screenshot("search_configuration_french")
        
        with allure.step("Step 3: Verify select flight page loads"):
            select_flight_page = SelectFlightPage(driver)
            assert select_flight_page.is_page_loaded(), "Select flight page should load successfully"
            select_flight_page.take_screenshot("select_flight_loaded")
        
        with allure.step("Step 4: Capture network session data"):
            # Simulate capturing network data from browser devtools
            session_data = select_flight_page.capture_session_data()
            
            # Attach session data to Allure report
            allure.attach(
                json.dumps(session_data, indent=2),
                name="Session_Data",
                attachment_type=allure.attachment_type.JSON
            )
            
            # Validate session data structure
            assert "session_id" in session_data, "Session data should contain session_id"
            assert "flight_data" in session_data, "Session data should contain flight_data"
            assert "timestamp" in session_data, "Session data should contain timestamp"
        
        execution_time = time.time() - start_time
        
        # Save result to database
        db.insert_result(
            test_name="test_login_and_search",
            status="PASS",
            browser=Config.BROWSER,
            url=Config.BASE_URL_1,
            execution_time=f"{execution_time:.2f}s"
        )