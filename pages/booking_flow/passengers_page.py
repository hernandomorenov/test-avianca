from selenium.webdriver.common.by import By
from utils.actions import Actions
import allure

class PassengersPage(Actions):
    # Locators
    CONTINUE_BUTTON = (By.ID, "continue-passengers")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Fill passenger {index} information - type: {passenger_type}")
    def fill_passenger_info(self, index, passenger_type, first_name, last_name, birth_date):
        # Dynamic locators based on passenger index
        first_name_locator = (By.NAME, f"passengers[{index}].firstName")
        last_name_locator = (By.NAME, f"passengers[{index}].lastName")
        birth_date_locator = (By.NAME, f"passengers[{index}].birthDate")
        
        self.type_text(first_name_locator, first_name)
        self.type_text(last_name_locator, last_name)
        self.type_text(birth_date_locator, birth_date)
        return self
    
    @allure.step("Continue to services page")
    def continue_to_services(self):
        self.click(self.CONTINUE_BUTTON)
        return self
    
    @allure.step("Verify page loaded")
    def is_page_loaded(self):
        try:
            self.find_element(self.CONTINUE_BUTTON)
            return True
        except:
            return False