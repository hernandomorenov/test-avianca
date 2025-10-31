#!/usr/bin/env python3
import os
import requests
import zipfile
import platform

def download_chrome_driver():
    """Download ChromeDriver manually"""
    print("📥 Downloading ChromeDriver manually...")
    
    # Determine the correct version based on system
    system = platform.system().lower()
    architecture = "win32"  # Default for Windows
    
    if system == "windows":
        url = "https://storage.googleapis.com/chrome-for-testing-public/120.0.6099.109/win32/chromedriver-win32.zip"
        zip_name = "chromedriver-win32.zip"
        exe_name = "chromedriver.exe"
    else:
        print("❌ Unsupported system for manual download")
        return False
    
    # Download and extract
    try:
        response = requests.get(url, stream=True)
        with open(zip_name, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        # Extract
        with zipfile.ZipFile(zip_name, 'r') as zip_ref:
            zip_ref.extractall("drivers")
        
        # Move executable to root drivers directory
        extracted_path = f"drivers/chromedriver-win32/{exe_name}"
        if os.path.exists(extracted_path):
            os.rename(extracted_path, f"drivers/{exe_name}")
        
        # Cleanup
        os.remove(zip_name)
        print("✅ ChromeDriver downloaded successfully")
        return True
        
    except Exception as e:
        print(f"❌ Failed to download ChromeDriver: {e}")
        return False

def setup_drivers_directory():
    """Create drivers directory"""
    if not os.path.exists("drivers"):
        os.makedirs("drivers")
        print("📁 Created drivers directory")

if __name__ == "__main__":
    print("🔧 Manual Driver Setup")
    setup_drivers_directory()
    download_chrome_driver()