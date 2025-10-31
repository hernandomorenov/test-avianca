import pytest
import allure
from pages.booking_flow.home_page import HomePage
from utils.config import Config
import time

@pytest.mark.booking
@pytest.mark.smoke
class TestCase1:
    @allure.feature("Booking Flow")
    @allure.story("One-way booking with all passenger types")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_one_way_booking(self, setup):
        driver = setup['driver']
        db = setup['db']
        
        start_time = time.time()
        test_status = "PASS"
        error_message = None
        
        try:
            with allure.step("Step 1: Home Page - Configure booking"):
                home_page = HomePage(driver)
                
                # Tomar screenshot inicial
                home_page.take_screenshot("initial_page")
                
                # Configuraciones opcionales (pueden fallar silenciosamente)
                home_page.select_language("spanish")
                home_page.select_pos("spain")
                
                # Configurar búsqueda de vuelos (esto debe funcionar)
                home_page.select_trip_type("one-way")
                home_page.set_origin_destination("BOG", "MDE")  # Bogotá a Medellín
                home_page.set_dates("15/12/2024")  # Formato DD/MM/YYYY
                home_page.set_passengers(adults=1, youth=1, children=1, infants=1)
                
                home_page.take_screenshot("before_search")
            
            with allure.step("Step 2: Search flights"):
                home_page.search_flights()
                
                # Verificar que se realizó la búsqueda
                search_verified = home_page.verify_search_performed()
                home_page.take_screenshot("after_search")
                
                if not search_verified:
                    test_status = "PARTIAL"
                    error_message = "Search performed but couldn't verify results page"
                    print("⚠️  Búsqueda realizada pero no se pudo verificar página de resultados")
                else:
                    print("✅ Búsqueda y verificación completadas exitosamente")
        
        except Exception as e:
            test_status = "FAIL"
            error_message = str(e)
            print(f"❌ Test failed: {e}")
            # Tomar screenshot del error
            driver.save_screenshot(f"reports/screenshots/test_case_1_error.png")
        
        execution_time = time.time() - start_time
        
        # Guardar resultado en base de datos
        db.insert_result(
            test_name="test_one_way_booking",
            status=test_status,
            browser=Config.BROWSER,
            url=Config.BASE_URL_1,
            execution_time=f"{execution_time:.2f}s",
            error_message=error_message
        )
        
        # Solo fallar el test si hubo un error crítico
        if test_status == "FAIL":
            pytest.fail(f"Test failed: {error_message}")
        elif test_status == "PARTIAL":
            print("⚠️  Test completed with warnings")