from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import json

class SelectorIdentifier:
    def __init__(self):
        options = Options()
        options.add_argument("--start-maximized")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        
        self.driver = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.driver, 10)
    
    def find_selectors(self):
        """Identifica automáticamente los selectores en la página"""
        try:
            print("🌐 Cargando página...")
            self.driver.get("https://nuxqa4.avtest.ink/es/")
            time.sleep(5)
            
            selectors = {}
            
            # 1. Buscar selector de idioma
            selectors['language'] = self._find_language_selector()
            
            # 2. Buscar selector de POS/País
            selectors['pos'] = self._find_pos_selector()
            
            # 3. Buscar tipo de viaje
            selectors['trip_type'] = self._find_trip_type_selectors()
            
            # 4. Buscar campos de origen y destino
            selectors['origin_destination'] = self._find_origin_destination_selectors()
            
            # 5. Buscar campos de fecha
            selectors['dates'] = self._find_date_selectors()
            
            # 6. Buscar selector de pasajeros
            selectors['passengers'] = self._find_passenger_selector()
            
            # 7. Buscar botón de búsqueda
            selectors['search_button'] = self._find_search_button()
            
            # 8. Buscar elementos de login
            selectors['login'] = self._find_login_selectors()
            
            # 9. Buscar elementos de header y footer
            selectors['navigation'] = self._find_navigation_selectors()
            
            # Guardar resultados
            self._save_selectors(selectors)
            
            return selectors
            
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def _find_language_selector(self):
        """Buscar selector de idioma"""
        print("\n🔍 Buscando selector de idioma...")
        language_selectors = [
            "//select[contains(@id, 'language')]",
            "//select[contains(@name, 'language')]",
            "//select[contains(@class, 'language')]",
            "//div[contains(@class, 'language')]//select",
            "//select[contains(@id, 'lang')]",
            "//select[contains(@name, 'lang')]"
        ]
        
        for selector in language_selectors:
            try:
                element = self.driver.find_element(By.XPATH, selector)
                options = element.find_elements(By.TAG_NAME, "option")
                option_texts = [opt.text for opt in options if opt.text]
                
                print(f"✅ Selector encontrado: {selector}")
                print(f"   Opciones: {option_texts}")
                
                return {
                    'selector': selector,
                    'type': 'dropdown',
                    'options': option_texts
                }
            except:
                continue
        
        print("❌ No se encontró selector de idioma")
        return None
    
    def _find_pos_selector(self):
        """Buscar selector de POS/País"""
        print("\n🔍 Buscando selector de POS/País...")
        pos_selectors = [
            "//select[contains(@id, 'pos')]",
            "//select[contains(@name, 'pos')]",
            "//select[contains(@id, 'country')]",
            "//select[contains(@name, 'country')]",
            "//select[contains(@class, 'country')]",
            "//select[contains(@class, 'pos')]",
            "//div[contains(@class, 'country')]//select"
        ]
        
        for selector in pos_selectors:
            try:
                element = self.driver.find_element(By.XPATH, selector)
                options = element.find_elements(By.TAG_NAME, "option")
                option_texts = [opt.text for opt in options if opt.text]
                
                print(f"✅ Selector encontrado: {selector}")
                print(f"   Opciones: {option_texts}")
                
                return {
                    'selector': selector,
                    'type': 'dropdown',
                    'options': option_texts
                }
            except:
                continue
        
        print("❌ No se encontró selector de POS")
        return None
    
    def _find_trip_type_selectors(self):
        """Buscar selectores de tipo de viaje"""
        print("\n🔍 Buscando selectores de tipo de viaje...")
        trip_selectors = [
            "//input[@type='radio' and contains(@value, 'one')]",
            "//input[@type='radio' and contains(@value, 'round')]",
            "//input[contains(@id, 'one-way')]",
            "//input[contains(@id, 'round-trip')]",
            "//label[contains(text(), 'Solo ida')]//input",
            "//label[contains(text(), 'Ida y vuelta')]//input",
            "//button[contains(text(), 'Solo ida')]",
            "//button[contains(text(), 'Ida y vuelta')]"
        ]
        
        one_way = None
        round_trip = None
        
        for selector in trip_selectors:
            try:
                elements = self.driver.find_elements(By.XPATH, selector)
                for element in elements:
                    text = element.get_attribute('value') or element.get_attribute('id') or element.text
                    if 'one' in text.lower() or 'ida' in text.lower():
                        one_way = selector
                        print(f"✅ Solo ida: {selector}")
                    elif 'round' in text.lower() or 'vuelta' in text.lower():
                        round_trip = selector
                        print(f"✅ Ida y vuelta: {selector}")
            except:
                continue
        
        return {
            'one_way': one_way,
            'round_trip': round_trip
        }
    
    def _find_origin_destination_selectors(self):
        """Buscar campos de origen y destino"""
        print("\n🔍 Buscando campos de origen y destino...")
        
        origin_selectors = [
            "//input[contains(@id, 'origin')]",
            "//input[contains(@name, 'origin')]",
            "//input[contains(@placeholder, 'Origen')]",
            "//input[contains(@placeholder, 'Desde')]",
            "//input[@aria-label*='origen' or @aria-label*='desde']"
        ]
        
        destination_selectors = [
            "//input[contains(@id, 'destination')]",
            "//input[contains(@name, 'destination')]",
            "//input[contains(@placeholder, 'Destino')]",
            "//input[contains(@placeholder, 'Hacia')]",
            "//input[@aria-label*='destino' or @aria-label*='hacia']"
        ]
        
        origin = None
        destination = None
        
        for selector in origin_selectors:
            try:
                element = self.driver.find_element(By.XPATH, selector)
                origin = selector
                print(f"✅ Origen: {selector}")
                break
            except:
                continue
        
        for selector in destination_selectors:
            try:
                element = self.driver.find_element(By.XPATH, selector)
                destination = selector
                print(f"✅ Destino: {selector}")
                break
            except:
                continue
        
        return {
            'origin': origin,
            'destination': destination
        }
    
    def _find_date_selectors(self):
        """Buscar campos de fecha"""
        print("\n🔍 Buscando campos de fecha...")
        
        departure_selectors = [
            "//input[contains(@id, 'departure')]",
            "//input[contains(@name, 'departure')]",
            "//input[contains(@placeholder, 'Ida')]",
            "//input[contains(@placeholder, 'Salida')]",
            "//input[@aria-label*='ida' or @aria-label*='salida']"
        ]
        
        return_selectors = [
            "//input[contains(@id, 'return')]",
            "//input[contains(@name, 'return')]",
            "//input[contains(@placeholder, 'Vuelta')]",
            "//input[contains(@placeholder, 'Regreso')]",
            "//input[@aria-label*='vuelta' or @aria-label*='regreso']"
        ]
        
        departure = None
        return_date = None
        
        for selector in departure_selectors:
            try:
                element = self.driver.find_element(By.XPATH, selector)
                departure = selector
                print(f"✅ Fecha ida: {selector}")
                break
            except:
                continue
        
        for selector in return_selectors:
            try:
                element = self.driver.find_element(By.XPATH, selector)
                return_date = selector
                print(f"✅ Fecha vuelta: {selector}")
                break
            except:
                continue
        
        return {
            'departure': departure,
            'return': return_date
        }
    
    def _find_passenger_selector(self):
        """Buscar selector de pasajeros"""
        print("\n🔍 Buscando selector de pasajeros...")
        passenger_selectors = [
            "//div[contains(@id, 'passenger')]",
            "//div[contains(@class, 'passenger')]",
            "//button[contains(@id, 'passenger')]",
            "//button[contains(text(), 'pasajero') or contains(text(), 'passenger')]",
            "//div[contains(@class, 'traveler')]",
            "//select[contains(@id, 'passenger')]"
        ]
        
        for selector in passenger_selectors:
            try:
                element = self.driver.find_element(By.XPATH, selector)
                print(f"✅ Selector de pasajeros: {selector}")
                return {
                    'selector': selector,
                    'type': 'button' if 'button' in selector else 'dropdown'
                }
            except:
                continue
        
        print("❌ No se encontró selector de pasajeros")
        return None
    
    def _find_search_button(self):
        """Buscar botón de búsqueda"""
        print("\n🔍 Buscando botón de búsqueda...")
        search_selectors = [
            "//button[contains(text(), 'Buscar')]",
            "//button[contains(text(), 'Search')]",
            "//button[contains(@id, 'search')]",
            "//button[contains(@class, 'search')]",
            "//input[@type='submit' and contains(@value, 'Buscar')]",
            "//a[contains(text(), 'Buscar')]"
        ]
        
        for selector in search_selectors:
            try:
                element = self.driver.find_element(By.XPATH, selector)
                print(f"✅ Botón buscar: {selector}")
                return selector
            except:
                continue
        
        print("❌ No se encontró botón de búsqueda")
        return None
    
    def _find_login_selectors(self):
        """Buscar elementos de login"""
        print("\n🔍 Buscando elementos de login...")
        
        login_button_selectors = [
            "//button[contains(text(), 'Login')]",
            "//button[contains(text(), 'Iniciar')]",
            "//a[contains(text(), 'Login')]",
            "//a[contains(text(), 'Iniciar')]",
            "//button[contains(@id, 'login')]"
        ]
        
        username_selectors = [
            "//input[contains(@id, 'username')]",
            "//input[contains(@name, 'username')]",
            "//input[contains(@type, 'email')]",
            "//input[@placeholder*='usuario' or @placeholder*='email']"
        ]
        
        password_selectors = [
            "//input[contains(@id, 'password')]",
            "//input[contains(@name, 'password')]",
            "//input[contains(@type, 'password')]"
        ]
        
        login_submit_selectors = [
            "//button[@type='submit']",
            "//input[@type='submit']",
            "//button[contains(text(), 'Acceder')]"
        ]
        
        login_elements = {}
        
        for selector in login_button_selectors:
            try:
                element = self.driver.find_element(By.XPATH, selector)
                login_elements['login_button'] = selector
                print(f"✅ Botón login: {selector}")
                break
            except:
                continue
        
        for selector in username_selectors:
            try:
                element = self.driver.find_element(By.XPATH, selector)
                login_elements['username'] = selector
                print(f"✅ Campo usuario: {selector}")
                break
            except:
                continue
        
        for selector in password_selectors:
            try:
                element = self.driver.find_element(By.XPATH, selector)
                login_elements['password'] = selector
                print(f"✅ Campo contraseña: {selector}")
                break
            except:
                continue
        
        for selector in login_submit_selectors:
            try:
                element = self.driver.find_element(By.XPATH, selector)
                login_elements['login_submit'] = selector
                print(f"✅ Botón enviar login: {selector}")
                break
            except:
                continue
        
        return login_elements
    
    def _find_navigation_selectors(self):
        """Buscar elementos de navegación"""
        print("\n🔍 Buscando elementos de navegación...")
        
        # Buscar enlaces del header
        header_links = []
        header_selectors = [
            "//nav//a",
            "//header//a",
            "//div[contains(@class, 'navbar')]//a",
            "//div[contains(@class, 'header')]//a"
        ]
        
        for selector in header_selectors:
            try:
                elements = self.driver.find_elements(By.XPATH, selector)
                for element in elements:
                    text = element.text.strip()
                    href = element.get_attribute('href')
                    if text and len(text) < 50:  # Filtrar textos muy largos
                        header_links.append({
                            'text': text,
                            'selector': f"//a[contains(text(), '{text}')]",
                            'href': href
                        })
                if header_links:
                    break
            except:
                continue
        
        # Buscar enlaces del footer
        footer_links = []
        footer_selectors = [
            "//footer//a",
            "//div[contains(@class, 'footer')]//a"
        ]
        
        for selector in footer_selectors:
            try:
                elements = self.driver.find_elements(By.XPATH, selector)
                for element in elements:
                    text = element.text.strip()
                    href = element.get_attribute('href')
                    if text and len(text) < 50:
                        footer_links.append({
                            'text': text,
                            'selector': f"//footer//a[contains(text(), '{text}')]",
                            'href': href
                        })
                if footer_links:
                    break
            except:
                continue
        
        print(f"✅ Enlaces header encontrados: {len(header_links)}")
        print(f"✅ Enlaces footer encontrados: {len(footer_links)}")
        
        return {
            'header_links': header_links[:3],  # Primeros 3 enlaces
            'footer_links': footer_links[:4]   # Primeros 4 enlaces
        }
    
    def _save_selectors(self, selectors):
        """Guardar selectores en archivo JSON"""
        with open('identified_selectors.json', 'w', encoding='utf-8') as f:
            json.dump(selectors, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 Selectores guardados en 'identified_selectors.json'")
    
    def close(self):
        """Cerrar el navegador"""
        self.driver.quit()

def main():
    identifier = SelectorIdentifier()
    try:
        selectors = identifier.find_selectors()
        
        if selectors:
            print("\n" + "="*50)
            print("🎯 RESUMEN DE SELECTORES IDENTIFICADOS")
            print("="*50)
            
            for category, data in selectors.items():
                if data:
                    print(f"\n📋 {category.upper()}:")
                    if isinstance(data, dict):
                        for key, value in data.items():
                            if value:
                                print(f"   {key}: {value}")
                    else:
                        print(f"   {data}")
        
        print("\n🎉 Identificación completada!")
        
    except Exception as e:
        print(f"❌ Error durante la identificación: {e}")
    finally:
        identifier.close()

if __name__ == "__main__":
    main()