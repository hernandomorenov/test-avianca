from selenium.webdriver.common.by import By
from utils.actions import Actions
import allure

class SeatmapPage(Actions):
    # Locators
    ECONOMY_SEAT = (By.XPATH, "//div[contains(@class, 'economy-seat')]")
    PLUS_SEAT = (By.XPATH, "//div[contains(@class, 'plus-seat')]")
    PREMIUM_SEAT = (By.XPATH, "//div[contains(@class, 'premium-seat')]")
    CONTINUE_BUTTON = (By.ID, "continue-seatmap")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Select seat type: {seat_type}")
    def select_seats(self, seat_type):
        if seat_type.lower() == "economy":
            self.click(self.ECONOMY_SEAT)
        elif seat_type.lower() == "plus":
            self.click(self.PLUS_SEAT)
        elif seat_type.lower() == "premium":
            self.click(self.PREMIUM_SEAT)
        return self
    
    @allure.step("Select various seat types")
    def select_various_seat_types(self):
        # Try to select different seat types if available
        seat_types = [
            ("plus", self.PLUS_SEAT),
            ("economy", self.ECONOMY_SEAT), 
            ("premium", self.PREMIUM_SEAT),
            ("economy", self.ECONOMY_SEAT)
        ]
        
        selected_count = 0
        for seat_name, seat_locator in seat_types:
            try:
                self.click(seat_locator)
                selected_count += 1
                self.logger.info(f"Selected {seat_name} seat")
            except:
                self.logger.info(f"{seat_name} seat not available")
                continue
        
        return selected_count > 0
    
    @allure.step("Continue to payments page")
    def continue_to_payments(self):
        self.click(self.CONTINUE_BUTTON)
        return self
    
    @allure.step("Verify page loaded")
    def is_page_loaded(self):
        try:
            self.find_element(self.CONTINUE_BUTTON)
            return True
        except:
            return False