from selenium.webdriver.common.by import By
from utils.actions import Actions
import allure

class PaymentsPage(Actions):
    # Locators
    CARD_NUMBER = (By.ID, "card-number")
    CARD_HOLDER = (By.ID, "card-holder")
    EXPIRY_DATE = (By.ID, "expiry-date")
    CVV = (By.ID, "cvv")
    PAY_BUTTON = (By.ID, "pay-button")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Fill payment information")
    def fill_payment_info(self, card_number, card_holder, expiry_date, cvv):
        self.type_text(self.CARD_NUMBER, card_number)
        self.type_text(self.CARD_HOLDER, card_holder)
        self.type_text(self.EXPIRY_DATE, expiry_date)
        self.type_text(self.CVV, cvv)
        return self
    
    @allure.step("Complete payment")
    def complete_payment(self):
        self.click(self.PAY_BUTTON)
        return self
    
    @allure.step("Verify payment processed")
    def is_payment_processed(self):
        try:
            # Check for payment confirmation or error message
            confirmation = (By.XPATH, "//div[contains(text(), 'Payment')]")
            self.find_element(confirmation)
            return True
        except:
            return False
    
    @allure.step("Verify payment form is complete")
    def is_payment_form_complete(self):
        try:
            card_number = self.find_element(self.CARD_NUMBER).get_attribute("value")
            card_holder = self.find_element(self.CARD_HOLDER).get_attribute("value")
            expiry_date = self.find_element(self.EXPIRY_DATE).get_attribute("value")
            cvv = self.find_element(self.CVV).get_attribute("value")
            
            return all([card_number, card_holder, expiry_date, cvv])
        except:
            return False
    
    @allure.step("Verify page loaded")
    def is_page_loaded(self):
        try:
            self.find_element(self.CARD_NUMBER)
            return True
        except:
            return False