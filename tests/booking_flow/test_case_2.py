import pytest
import allure
from pages.booking_flow.home_page import HomePage
from pages.booking_flow.select_flight_page import SelectFlightPage
from pages.booking_flow.passengers_page import PassengersPage
from pages.booking_flow.services_page import ServicesPage
from pages.booking_flow.seatmap_page import SeatmapPage
from pages.booking_flow.payments_page import PaymentsPage
from utils.config import Config
import time

@pytest.mark.booking
@pytest.mark.regression
class TestCase2:
    @allure.feature("Booking Flow")
    @allure.story("Round-trip booking with mixed fare types")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_round_trip_booking(self, setup):
        driver = setup['driver']
        db = setup['db']
        
        start_time = time.time()
        
        with allure.step("Step 1: Home Page - Configure round-trip booking"):
            home_page = HomePage(driver)
            
            home_page.select_language("english")
            home_page.select_pos("chile")
            home_page.select_trip_type("round-trip")
            home_page.set_origin_destination("SCL", "BOG")
            home_page.set_dates("2024-12-15", "2024-12-20")
            home_page.set_passengers(adults=1, youth=1, children=1, infants=1)
            home_page.search_flights()
            
            home_page.take_screenshot("home_page_round_trip")
        
        with allure.step("Step 2: Select Flight - Choose Basic outbound and Flex return"):
            select_flight_page = SelectFlightPage(driver)
            assert select_flight_page.is_page_loaded(), "Select flight page should load"
            select_flight_page.select_round_trip_fares("Basic", "Flex")
            select_flight_page.continue_to_passengers()
            
            select_flight_page.take_screenshot("select_flight_round_trip")
        
        with allure.step("Step 3: Passengers - Fill passenger information"):
            passengers_page = PassengersPage(driver)
            assert passengers_page.is_page_loaded(), "Passengers page should load"
            
            passengers_page.fill_passenger_info(0, "Adult", "Carlos", "Silva", "1985-05-15")
            passengers_page.fill_passenger_info(1, "Youth", "Laura", "Mendez", "2006-08-22")
            passengers_page.fill_passenger_info(2, "Child", "Diego", "Rojas", "2016-12-10")
            passengers_page.fill_passenger_info(3, "Infant", "Sofia", "Castillo", "2023-03-18")
            passengers_page.continue_to_services()
            
            passengers_page.take_screenshot("passengers_round_trip")
        
        with allure.step("Step 4: Services - Select Avianca Lounges or alternative"):
            services_page = ServicesPage(driver)
            assert services_page.is_page_loaded(), "Services page should load"
            
            if services_page.is_service_available("avianca_lounges"):
                services_page.select_service("avianca_lounges")
                allure.attach("Selected: Avianca Lounges", name="Service Selection", attachment_type=allure.attachment_type.TEXT)
            else:
                services_selected = services_page.select_any_available_service()
                assert services_selected, "Should select at least one service"
                allure.attach("Selected: Alternative service", name="Service Selection", attachment_type=allure.attachment_type.TEXT)
            
            services_page.continue_to_seatmap()
            services_page.take_screenshot("services_round_trip")
        
        with allure.step("Step 5: Seatmap - Select different seat types"):
            seatmap_page = SeatmapPage(driver)
            assert seatmap_page.is_page_loaded(), "Seatmap page should load"
            
            seats_selected = seatmap_page.select_various_seat_types()
            assert seats_selected, "Should select at least one seat"
            
            seatmap_page.continue_to_payments()
            seatmap_page.take_screenshot("seatmap_round_trip")
        
        with allure.step("Step 6: Payments - Fill payment info but don't submit"):
            payments_page = PaymentsPage(driver)
            assert payments_page.is_page_loaded(), "Payments page should load"
            
            payments_page.fill_payment_info(
                card_number=Config.TEST_CARD_NUMBER,
                card_holder=Config.TEST_CARD_HOLDER,
                expiry_date=Config.TEST_EXPIRY_DATE,
                cvv=Config.TEST_CVV
            )
            
            # Don't submit payment, just validate form is filled
            assert payments_page.is_payment_form_complete(), "Payment form should be completely filled"
            
            payments_page.take_screenshot("payments_round_trip")
            
            allure.attach("Payment form filled but not submitted", name="Payment Status", attachment_type=allure.attachment_type.TEXT)
        
        execution_time = time.time() - start_time
        
        # Save result to database
        db.insert_result(
            test_name="test_round_trip_booking",
            status="PASS",
            browser=Config.BROWSER,
            url=Config.BASE_URL_1,
            execution_time=f"{execution_time:.2f}s"
        )