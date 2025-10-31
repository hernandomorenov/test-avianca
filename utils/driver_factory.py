import os
import sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from utils.config import Config

class DriverFactory:
    @staticmethod
    def create_driver():
        """Create WebDriver instance with robust error handling"""
        browser = Config.BROWSER.lower()
        
        if browser == "chrome":
            return DriverFactory._create_chrome_driver()
        elif browser == "firefox":
            return DriverFactory._create_firefox_driver()
        else:
            raise ValueError(f"Unsupported browser: {browser}")
    
    @staticmethod
    def _create_chrome_driver():
        """Create Chrome driver with multiple fallback options"""
        options = Config.get_chrome_options()
        
        # Try multiple approaches
        approaches = [
            # Approach 1: Use system Chrome (if in PATH)
            lambda: webdriver.Chrome(options=options),
            
            # Approach 2: Use webdriver_manager with specific version
            lambda: DriverFactory._create_chrome_with_manager(options),
            
            # Approach 3: Manual driver path (if known)
            lambda: DriverFactory._create_chrome_manual(options)
        ]
        
        for i, approach in enumerate(approaches, 1):
            try:
                print(f"🔄 Attempting Chrome approach {i}...")
                driver = approach()
                print("✅ Chrome driver created successfully")
                return driver
            except Exception as e:
                print(f"❌ Chrome approach {i} failed: {e}")
                if i == len(approaches):
                    raise e
    
    @staticmethod
    def _create_chrome_with_manager(options):
        """Create Chrome driver using webdriver_manager"""
        from webdriver_manager.chrome import ChromeDriverManager
        from selenium.webdriver.chrome.service import Service as ChromeService
        
        driver_path = ChromeDriverManager().install()
        service = ChromeService(driver_path)
        return webdriver.Chrome(service=service, options=options)
    
    @staticmethod
    def _create_chrome_manual(options):
        """Create Chrome driver with manual path"""
        # Common ChromeDriver paths
        common_paths = [
            "C:/WebDriver/bin/chromedriver.exe",
            "chromedriver.exe",
            "./drivers/chromedriver.exe"
        ]
        
        for path in common_paths:
            if os.path.exists(path):
                from selenium.webdriver.chrome.service import Service as ChromeService
                service = ChromeService(path)
                return webdriver.Chrome(service=service, options=options)
        
        raise Exception("No manual ChromeDriver path found")
    
    @staticmethod
    def _create_firefox_driver():
        """Create Firefox driver with multiple fallback options"""
        options = Config.get_firefox_options()
        
        approaches = [
            # Approach 1: Use system Firefox (if in PATH)
            lambda: webdriver.Firefox(options=options),
            
            # Approach 2: Use webdriver_manager
            lambda: DriverFactory._create_firefox_with_manager(options),
        ]
        
        for i, approach in enumerate(approaches, 1):
            try:
                print(f"🔄 Attempting Firefox approach {i}...")
                driver = approach()
                print("✅ Firefox driver created successfully")
                return driver
            except Exception as e:
                print(f"❌ Firefox approach {i} failed: {e}")
                if i == len(approaches):
                    raise e
    
    @staticmethod
    def _create_firefox_with_manager(options):
        """Create Firefox driver using webdriver_manager"""
        from webdriver_manager.firefox import GeckoDriverManager
        from selenium.webdriver.firefox.service import Service as FirefoxService
        
        driver_path = GeckoDriverManager().install()
        service = FirefoxService(driver_path)
        return webdriver.Firefox(service=service, options=options)