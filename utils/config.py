import os
import logging
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

class Config:
    # URLs
    BASE_URL_1 = "https://nuxqa4.avtest.ink/"
    BASE_URL_2 = "https://nuxqa5.avtest.ink/"
    
    # Browser configurations - with better defaults
    BROWSER = os.getenv("BROWSER", "chrome").lower()  # chrome or firefox
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
    
    # Timeouts
    IMPLICIT_WAIT = 15
    EXPLICIT_WAIT = 30
    PAGE_LOAD_TIMEOUT = 60
    
    # Paths
    SCREENSHOT_DIR = "reports/screenshots"
    VIDEO_DIR = "reports/videos"
    ALLURE_DIR = "reports/allure-results"
    
    # Test Data
    TEST_USERNAME = "21734198706"
    TEST_PASSWORD = "Lifemiles1"
    
    # Languages
    LANGUAGES = {
        "spanish": "Español",
        "english": "English", 
        "french": "Français",
        "portuguese": "Português"
    }
    
    # POS Countries
    POS_COUNTRIES = {
        "spain": "España",
        "chile": "Chile", 
        "france": "France",
        "other": "Otros países"
    }
    
    # Test Data for bookings
    TEST_CARD_NUMBER = "4111111111111111"
    TEST_CARD_HOLDER = "TEST USER"
    TEST_EXPIRY_DATE = "12/25"
    TEST_CVV = "123"
    
    @classmethod
    def get_chrome_options(cls):
        options = ChromeOptions()
        if cls.HEADLESS:
            options.add_argument("--headless=new")  # Use new headless mode
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        options.add_experimental_option('prefs', {
            'download.default_directory': os.path.abspath('downloads'),
            'download.prompt_for_download': False,
        })
        return options
    
    @classmethod
    def get_firefox_options(cls):
        options = FirefoxOptions()
        if cls.HEADLESS:
            options.add_argument("--headless")
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        options.set_preference("dom.webdriver.enabled", False)
        options.set_preference("useAutomationExtension", False)
        return options