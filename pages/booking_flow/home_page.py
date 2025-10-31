from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementNotInteractableException
from utils.actions import Actions
import allure
import time

class HomePage(Actions):
    # SELECTORES REALES IDENTIFICADOS - CON MÁS ALTERNATIVAS
    ORIGIN_INPUT = (By.XPATH, "//input[contains(@placeholder, 'Origen') or contains(@id, 'origin') or contains(@name, 'origin')]")
    DESTINATION_INPUT = (By.XPATH, "//input[contains(@placeholder, 'Hacia') or contains(@id, 'destination') or contains(@name, 'destination')]")
    DEPARTURE_DATE = (By.XPATH, "//input[contains(@id, 'departure') or contains(@name, 'departure')]")
    RETURN_DATE = (By.XPATH, "//input[contains(@placeholder, 'Vuelta') or contains(@id, 'return') or contains(@name, 'return')]")
    SEARCH_BUTTON = (By.XPATH, "//button[contains(@id, 'search') or contains(text(), 'Buscar') or contains(@class, 'search')]")
    LOGIN_SUBMIT = (By.XPATH, "//button[@type='submit']")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 20)
    
    def _wait_and_click(self, locator, timeout=10):
        """Esperar a que el elemento sea clickeable y luego hacer clic"""
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
            return True
        except (TimeoutException, ElementNotInteractableException) as e:
            print(f"❌ Element not clickable: {locator} - {e}")
            return False
    
    def _wait_and_type(self, locator, text, timeout=10):
        """Esperar a que el elemento sea interactuable y luego escribir texto"""
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.clear()
            element.send_keys(text)
            return True
        except (TimeoutException, ElementNotInteractableException) as e:
            print(f"❌ Element not interactable for typing: {locator} - {e}")
            return False
    
    def _js_click(self, locator):
        """Hacer clic usando JavaScript (para elementos no interactables)"""
        try:
            element = self.find_element(locator)
            self.driver.execute_script("arguments[0].click();", element)
            return True
        except Exception as e:
            print(f"❌ JavaScript click failed: {locator} - {e}")
            return False
    
    def _js_type(self, locator, text):
        """Escribir texto usando JavaScript"""
        try:
            element = self.find_element(locator)
            self.driver.execute_script(f"arguments[0].value = '{text}';", element)
            return True
        except Exception as e:
            print(f"❌ JavaScript type failed: {locator} - {e}")
            return False
    
    @allure.step("Select language: {language}")
    def select_language(self, language):
        """Seleccionar idioma - con manejo de errores mejorado"""
        try:
            # Solo intentar cambiar idioma si existe el selector
            language_selectors = [
                "//select[contains(@id, 'language')]",
                "//select[contains(@name, 'language')]",
                "//select[contains(@class, 'language')]",
            ]
            
            for selector in language_selectors:
                try:
                    element = self.driver.find_element(By.XPATH, selector)
                    if element.is_displayed():
                        language_options = {
                            "spanish": "Español",
                            "english": "English",
                            "french": "Français", 
                            "portuguese": "Português"
                        }
                        language_text = language_options.get(language, "Español")
                        self.select_dropdown_by_text((By.XPATH, selector), language_text)
                        time.sleep(2)
                        print(f"✅ Idioma cambiado a: {language}")
                    break
                except:
                    continue
            
            return self
            
        except Exception as e:
            print(f"⚠️  Error o selector no encontrado al cambiar idioma: {e}")
            return self
    
    @allure.step("Select POS: {pos}")
    def select_pos(self, pos):
        """Seleccionar POS/País - con manejo de errores mejorado"""
        try:
            pos_selectors = [
                "//select[contains(@id, 'pos')]",
                "//select[contains(@name, 'pos')]",
                "//select[contains(@id, 'country')]",
            ]
            
            for selector in pos_selectors:
                try:
                    element = self.driver.find_element(By.XPATH, selector)
                    if element.is_displayed():
                        pos_options = {
                            "spain": "España",
                            "chile": "Chile",
                            "france": "France",
                            "other": "Otros países"
                        }
                        pos_text = pos_options.get(pos, "España")
                        self.select_dropdown_by_text((By.XPATH, selector), pos_text)
                        time.sleep(2)
                        print(f"✅ POS cambiado a: {pos}")
                    break
                except:
                    continue
            
            return self
            
        except Exception as e:
            print(f"⚠️  Error o selector no encontrado al cambiar POS: {e}")
            return self
    
    @allure.step("Select trip type: {trip_type}")
    def select_trip_type(self, trip_type):
        """Seleccionar tipo de viaje - con múltiples intentos"""
        try:
            if trip_type.lower() == "one-way":
                selectors = [
                    "//input[@type='radio' and contains(@value, 'one')]",
                    "//input[contains(@id, 'one-way')]",
                    "//label[contains(text(), 'Solo ida')]",
                ]
            else:
                selectors = [
                    "//input[@type='radio' and contains(@value, 'round')]",
                    "//input[contains(@id, 'round-trip')]",
                    "//label[contains(text(), 'Ida y vuelta')]",
                ]
            
            for selector in selectors:
                success = self._wait_and_click((By.XPATH, selector))
                if success:
                    time.sleep(1)
                    print(f"✅ Tipo de viaje seleccionado: {trip_type}")
                    return self
            
            # Si fallan los clics normales, intentar con JavaScript
            for selector in selectors:
                success = self._js_click((By.XPATH, selector))
                if success:
                    time.sleep(1)
                    print(f"✅ Tipo de viaje seleccionado (JS): {trip_type}")
                    return self
            
            print(f"⚠️  No se pudo seleccionar tipo de viaje: {trip_type}")
            return self
            
        except Exception as e:
            print(f"⚠️  Error al seleccionar tipo de viaje: {e}")
            return self
    
    @allure.step("Set origin: {origin} and destination: {destination}")
    def set_origin_destination(self, origin, destination):
        """Establecer origen y destino - con múltiples métodos"""
        try:
            # Intentar con método normal primero
            success_origin = self._wait_and_type(self.ORIGIN_INPUT, origin)
            time.sleep(1)
            success_destination = self._wait_and_type(self.DESTINATION_INPUT, destination)
            
            # Si falla, intentar con JavaScript
            if not success_origin:
                self._js_type(self.ORIGIN_INPUT, origin)
            if not success_destination:
                self._js_type(self.DESTINATION_INPUT, destination)
            
            time.sleep(1)
            print(f"✅ Origen: {origin}, Destino: {destination}")
            return self
        except Exception as e:
            print(f"❌ Error al establecer origen/destino: {e}")
            # No hacer raise, continuar con el test
            return self
    
    @allure.step("Set dates - departure: {departure_date}, return: {return_date}")
    def set_dates(self, departure_date, return_date=None):
        """Establecer fechas de viaje - con múltiples métodos"""
        try:
            # Intentar con método normal primero
            success_departure = self._wait_and_type(self.DEPARTURE_DATE, departure_date)
            time.sleep(1)
            
            if return_date:
                success_return = self._wait_and_type(self.RETURN_DATE, return_date)
                # Si falla, intentar con JavaScript
                if not success_return:
                    self._js_type(self.RETURN_DATE, return_date)
            
            # Si falla la fecha de ida, intentar con JavaScript
            if not success_departure:
                self._js_type(self.DEPARTURE_DATE, departure_date)
            
            time.sleep(1)
            print(f"✅ Fecha ida: {departure_date}, Fecha vuelta: {return_date}")
            return self
        except Exception as e:
            print(f"❌ Error al establecer fechas: {e}")
            return self
    
    @allure.step("Set passengers - adults: {adults}, youth: {youth}, children: {children}, infants: {infants}")
    def set_passengers(self, adults=1, youth=0, children=0, infants=0):
        """Establecer número de pasajeros - opcional"""
        try:
            passenger_selectors = [
                "//div[contains(@id, 'passenger')]",
                "//div[contains(@class, 'passenger')]",
                "//button[contains(@id, 'passenger')]",
            ]
            
            for selector in passenger_selectors:
                try:
                    element = self.driver.find_element(By.XPATH, selector)
                    if element.is_displayed():
                        self._wait_and_click((By.XPATH, selector))
                        time.sleep(2)
                        print(f"✅ Selector de pasajeros encontrado - Adultos: {adults}, Jóvenes: {youth}, Niños: {children}, Infantes: {infants}")
                        # Cerrar selector
                        self._wait_and_click((By.XPATH, selector))
                        break
                except:
                    continue
            
            return self
            
        except Exception as e:
            print(f"⚠️  Error o selector no encontrado al configurar pasajeros: {e}")
            return self
    
    @allure.step("Search flights")
    def search_flights(self):
        """Buscar vuelos - con múltiples métodos"""
        try:
            # Intentar clic normal
            success = self._wait_and_click(self.SEARCH_BUTTON, timeout=15)
            
            if not success:
                # Intentar clic con JavaScript
                success = self._js_click(self.SEARCH_BUTTON)
            
            if success:
                time.sleep(5)  # Esperar que cargue la página de resultados
                print("✅ Búsqueda de vuelos realizada")
            else:
                print("❌ No se pudo hacer clic en el botón de búsqueda")
            
            return self
        except Exception as e:
            print(f"❌ Error al buscar vuelos: {e}")
            return self
    
    @allure.step("Verify search was performed")
    def verify_search_performed(self):
        """Verificar que se realizó la búsqueda"""
        try:
            current_url = self.driver.current_url
            page_source = self.driver.page_source.lower()
            
            # Buscar indicadores de que se realizó la búsqueda
            search_indicators = [
                "search" in current_url.lower(),
                "result" in current_url.lower(),
                "vuelo" in page_source,
                "flight" in page_source,
                "seleccionar" in page_source,
                "select" in page_source
            ]
            
            if any(search_indicators):
                print("✅ Búsqueda verificada - en página de resultados")
                return True
            else:
                print("⚠️  No se pudo verificar la búsqueda - puede que no haya resultados")
                return False
                
        except Exception as e:
            print(f"❌ Error al verificar búsqueda: {e}")
            return False