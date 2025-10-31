from selenium.webdriver.common.by import By
from utils.actions import Actions
import allure

class ServicesPage(Actions):
    # Locators
    AVIANCA_LOUNGES = (By.XPATH, "//div[contains(text(), 'Avianca Lounges')]")
    SKIP_SERVICES = (By.ID, "skip-services")
    CONTINUE_BUTTON = (By.ID, "continue-services")
    SERVICE_OPTIONS = (By.CLASS_NAME, "service-option")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Check if service is available: {service_name}")
    def is_service_available(self, service_name):
        try:
            if service_name == "avianca_lounges":
                self.find_element(self.AVIANCA_LOUNGES)
            return True
        except:
            return False
    
    @allure.step("Select service: {service_name}")
    def select_service(self, service_name):
        if service_name == "avianca_lounges":
            self.click(self.AVIANCA_LOUNGES)
        return self
    
    @allure.step("Select any available service")
    def select_any_available_service(self):
        try:
            # Try to select first available service
            first_service = (By.XPATH, "(//div[contains(@class, 'service-option')])[1]")
            self.click(first_service)
            return True
        except:
            self.logger.info("No services available to select")
            return False
    
    @allure.step("Skip all services")
    def skip_services(self):
        self.click(self.SKIP_SERVICES)
        return self
    
    @allure.step("Continue to seatmap page")
    def continue_to_seatmap(self):
        self.click(self.CONTINUE_BUTTON)
        return self
    
    @allure.step("Verify page loaded")
    def is_page_loaded(self):
        try:
            self.find_element(self.CONTINUE_BUTTON)
            return True
        except:
            return False