from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

def find_selectors():
    """Script para ayudar a identificar selectores en la página real"""
    options = Options()
    options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(options=options)
    
    try:
        driver.get("https://nuxqa4.avtest.ink/es/")
        time.sleep(3)
        
        print("🔍 Analizando elementos de la página...")
        print("=" * 50)
        
        # Buscar elementos comunes
        elements_to_find = [
            ("selector de idioma", "select", "language"),
            ("selector de POS", "select", "pos"),
            ("origen", "input", "origin"),
            ("destino", "input", "destination"), 
            ("fecha ida", "input", "departure"),
            ("fecha vuelta", "input", "return"),
            ("botón buscar", "button", "search"),
            ("botón login", "button", "login"),
        ]
        
        for element_name, tag, keyword in elements_to_find:
            print(f"\n📋 Buscando: {element_name}")
            
            # Buscar por ID
            elements_by_id = driver.find_elements(By.XPATH, f"//{tag}[contains(@id, '{keyword}')]")
            for elem in elements_by_id:
                print(f"   🆔 ID: {elem.get_attribute('id')}")
                
            # Buscar por name
            elements_by_name = driver.find_elements(By.XPATH, f"//{tag}[contains(@name, '{keyword}')]")
            for elem in elements_by_name:
                print(f"   📛 NAME: {elem.get_attribute('name')}")
                
            # Buscar por clase
            elements_by_class = driver.find_elements(By.XPATH, f"//{tag}[contains(@class, '{keyword}')]")
            for elem in elements_by_class:
                print(f"   🎯 CLASS: {elem.get_attribute('class')}")
                
            # Buscar por placeholder
            if tag == "input":
                elements_by_placeholder = driver.find_elements(By.XPATH, f"//input[contains(@placeholder, '{keyword}')]")
                for elem in elements_by_placeholder:
                    print(f"   📝 PLACEHOLDER: {elem.get_attribute('placeholder')}")
        
        print("\n" + "=" * 50)
        print("💡 Tips:")
        print("1. Usa F12 > Inspector para ver los elementos")
        print("2. Prefiere IDs sobre otros selectores")
        print("3. Si no hay ID, usa XPath con atributos únicos")
        
        input("Presiona Enter para cerrar...")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        driver.quit()

if __name__ == "__main__":
    find_selectors()