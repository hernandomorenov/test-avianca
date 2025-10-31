import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from utils.config import Config
from utils.database import TestResultsDB
from utils.video_capture import VideoRecorder
import time
import os

@pytest.fixture(scope="function")
def driver():
    browser = Config.BROWSER.lower()
    headless = Config.HEADLESS
    
    driver_instance = None
    try:
        print(f"🚀 Initializing {browser} browser...")
        
        if browser == "chrome":
            options = Config.get_chrome_options()
            driver_instance = webdriver.Chrome(options=options)
        elif browser == "firefox":
            options = Config.get_firefox_options()
            driver_instance = webdriver.Firefox(options=options)
        else:
            raise ValueError(f"Unsupported browser: {browser}")
        
        driver_instance.implicitly_wait(Config.IMPLICIT_WAIT)
        driver_instance.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
        
        try:
            driver_instance.maximize_window()
        except:
            driver_instance.set_window_size(1920, 1080)
        
        print(f"✅ {browser.capitalize()} browser initialized successfully")
        
    except Exception as e:
        print(f"❌ Browser setup failed: {e}")
        pytest.fail(f"Browser setup failed: {e}")
    
    yield driver_instance
    
    # Close driver if it was created
    if driver_instance:
        try:
            driver_instance.quit()
            print("✅ Browser closed successfully")
        except Exception as quit_error:
            print(f"⚠️  Error closing browser: {quit_error}")

@pytest.fixture(scope="function")
def setup(request, driver):
    """Setup fixture that provides driver and database to test classes"""
    
    # Initialize database
    db = TestResultsDB()
    
    # Start video recording
    test_name = request.node.name
    video_recorder = VideoRecorder(test_name)
    video_recorder.start_recording()
    
    # Use base URL
    base_url = Config.BASE_URL_1
    print(f"🌐 Opening URL: {base_url}")
    
    try:
        driver.get(base_url)
        time.sleep(5)  # Wait for page to load completely
        print(f"✅ Successfully opened: {driver.current_url}")
        print(f"📄 Page title: {driver.title}")
    except Exception as e:
        print(f"❌ Failed to open URL: {e}")
        pytest.fail(f"Failed to open URL {base_url}: {e}")
    
    # Setup for yield
    test_context = {
        'driver': driver,
        'db': db,
        'video_recorder': video_recorder
    }
    
    # Store in class if it's a class-based test
    if hasattr(request, 'cls') and request.cls:
        request.cls.driver = driver
        request.cls.db = db
        request.cls.video_recorder = video_recorder
    
    yield test_context
    
    # Teardown - ONLY ONE YIELD
    # Stop video recording and attach to Allure
    try:
        video_file = video_recorder.stop_recording()
        if os.path.exists(video_file):
            allure.attach.file(video_file, name="test_execution_video", 
                              attachment_type=allure.attachment_type.TEXT)
    except Exception as e:
        print(f"⚠️  Could not attach video: {e}")
    
    # Take screenshot on failure
    if hasattr(request.node, 'rep_call') and request.node.rep_call.failed:
        try:
            screenshot_path = f"reports/screenshots/{request.node.name}_failure.png"
            driver.save_screenshot(screenshot_path)
            allure.attach.file(screenshot_path, name="failure_screenshot", 
                              attachment_type=allure.attachment_type.PNG)
            print(f"📸 Screenshot taken: {screenshot_path}")
            
            # Save failure info to database
            error_msg = str(request.node.rep_call.longrepr) if hasattr(request.node.rep_call, 'longrepr') else "Unknown error"
            db.insert_result(
                test_name=request.node.name,
                status="FAIL",
                browser=Config.BROWSER,
                url=Config.BASE_URL_1,
                execution_time="N/A",
                error_message=error_msg,
                screenshot_path=screenshot_path
            )
        except Exception as e:
            print(f"⚠️  Could not take screenshot: {e}")

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

def pytest_configure(config):
    # Create necessary directories
    for directory in [Config.SCREENSHOT_DIR, Config.VIDEO_DIR, Config.ALLURE_DIR, "logs"]:
        if not os.path.exists(directory):
            os.makedirs(directory)
    
    print(f"🔧 Configuration: BROWSER={Config.BROWSER}, HEADLESS={Config.HEADLESS}")
    print(f"🔧 URLs: {Config.BASE_URL_1}, {Config.BASE_URL_2}")