from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from utils.logger import setup_logger
import allure
import time

class Actions:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)
        self.logger = setup_logger(self.__class__.__name__)
        self.action = ActionChains(driver)
    
    @allure.step("Find element: {locator}")
    def find_element(self, locator):
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            self.logger.info(f"Element found: {locator}")
            return element
        except TimeoutException:
            self.logger.error(f"Element not found: {locator}")
            raise
    
    @allure.step("Click element: {locator}")
    def click(self, locator):
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
            self.logger.info(f"Clicked element: {locator}")
        except TimeoutException:
            self.logger.error(f"Element not clickable: {locator}")
            raise
    
    @allure.step("Type text '{text}' in element: {locator}")
    def type_text(self, locator, text):
        try:
            element = self.find_element(locator)
            element.clear()
            element.send_keys(text)
            self.logger.info(f"Typed text '{text}' in element: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to type text in element {locator}: {e}")
            raise
    
    @allure.step("Get text from element: {locator}")
    def get_text(self, locator):
        try:
            element = self.find_element(locator)
            text = element.text
            self.logger.info(f"Got text '{text}' from element: {locator}")
            return text
        except Exception as e:
            self.logger.error(f"Failed to get text from element {locator}: {e}")
            raise
    
    @allure.step("Select dropdown option by visible text")
    def select_dropdown_by_text(self, dropdown_locator, option_text):
        try:
            dropdown = self.find_element(dropdown_locator)
            dropdown.click()
            time.sleep(1)
            
            # Buscar y hacer clic en la opción
            option_xpath = f"//option[contains(text(), '{option_text}')]"
            option_locator = ("xpath", option_xpath)
            self.click(option_locator)
            self.logger.info(f"Selected dropdown option: {option_text}")
        except Exception as e:
            self.logger.error(f"Failed to select dropdown option {option_text}: {e}")
            raise
    
    @allure.step("Wait for element to be visible: {locator}")
    def wait_for_element(self, locator, timeout=30):
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            self.logger.info(f"Element visible: {locator}")
            return element
        except TimeoutException:
            self.logger.error(f"Element not visible after {timeout} seconds: {locator}")
            raise
    
    @allure.step("Take screenshot: {name}")
    def take_screenshot(self, name):
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"reports/screenshots/{name}_{timestamp}.png"
        self.driver.save_screenshot(filename)
        allure.attach.file(filename, name=name, attachment_type=allure.attachment_type.PNG)
        self.logger.info(f"Screenshot taken: {filename}")
        return filename
    
    @allure.step("Scroll to element: {locator}")
    def scroll_to_element(self, locator):
        try:
            element = self.find_element(locator)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            self.logger.info(f"Scrolled to element: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to scroll to element {locator}: {e}")
            raise
    
    @allure.step("Hover over element: {locator}")
    def hover_over(self, locator):
        try:
            element = self.find_element(locator)
            self.action.move_to_element(element).perform()
            self.logger.info(f"Hovered over element: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to hover over element {locator}: {e}")
            raise
    
    @allure.step("Switch to frame: {locator}")
    def switch_to_frame(self, locator):
        try:
            frame = self.find_element(locator)
            self.driver.switch_to.frame(frame)
            self.logger.info(f"Switched to frame: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to switch to frame {locator}: {e}")
            raise
    
    @allure.step("Switch to default content")
    def switch_to_default_content(self):
        self.driver.switch_to.default_content()
        self.logger.info("Switched to default content")