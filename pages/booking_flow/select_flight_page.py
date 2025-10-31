from selenium.webdriver.common.by import By
from utils.actions import Actions
import allure

class SelectFlightPage(Actions):
    # Locators - estos son ejemplos, deben ajustarse al sitio real
    BASIC_FARE = (By.XPATH, "//div[contains(text(), 'Basic')]")
    FLEX_FARE = (By.XPATH, "//div[contains(text(), 'Flex')]")
    CONTINUE_BUTTON = (By.ID, "continue-btn")
    FLIGHT_OPTIONS = (By.CLASS_NAME, "flight-option")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Select fare type: {fare_type}")
    def select_fare_type(self, fare_type):
        if fare_type.lower() == "basic":
            self.click(self.BASIC_FARE)
        elif fare_type.lower() == "flex":
            self.click(self.FLEX_FARE)
        return self
    
    @allure.step("Select outbound fare: {outbound_fare} and return fare: {return_fare}")
    def select_round_trip_fares(self, outbound_fare, return_fare):
        # Select outbound fare
        outbound_locator = (By.XPATH, f"//div[contains(@class, 'outbound')]//div[contains(text(), '{outbound_fare}')]")
        self.click(outbound_locator)
        
        # Select return fare  
        return_locator = (By.XPATH, f"//div[contains(@class, 'return')]//div[contains(text(), '{return_fare}')]")
        self.click(return_locator)
        return self
    
    @allure.step("Continue to passengers page")
    def continue_to_passengers(self):
        self.click(self.CONTINUE_BUTTON)
        return self
    
    @allure.step("Verify page loaded")
    def is_page_loaded(self):
        try:
            self.find_element(self.FLIGHT_OPTIONS)
            return True
        except:
            return False
    
    @allure.step("Capture session data from network")
    def capture_session_data(self):
        # This would capture network data from browser devtools
        # For now, return simulated data
        session_data = {
            "session_id": "simulated_session_12345",
            "flight_data": "simulated_flight_data",
            "timestamp": "2024-01-01T00:00:00Z"
        }
        return session_data