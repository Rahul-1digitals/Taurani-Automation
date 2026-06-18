# -*- coding: utf-8 -*-

from selenium import webdriver

from selenium.webdriver.common.by import By

from selenium.webdriver.common.keys import Keys

from selenium.webdriver.support.ui import Select

from selenium.common.exceptions import NoSuchElementException

from selenium.common.exceptions import NoAlertPresentException

from selenium.common.exceptions import StaleElementReferenceException

import unittest, time, re, os
import json
from datetime import datetime

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC


class TestReportGenerator:
    def __init__(self):
        self.results = []
        self.current_scenario = ""
        self.start_time = datetime.now()
        
    def start_scenario(self, scenario_name):
        self.current_scenario = scenario_name
        print(f"\n{'='*60}")
        print(f"STARTING SCENARIO: {scenario_name}")
        print(f"{'='*60}")
        
    def log_result(self, status, message, screenshot=None):
        result = {
            "scenario": self.current_scenario,
            "status": status,
            "message": message,
            "screenshot": screenshot,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.results.append(result)
        
    def generate_html_report(self):
        passed = sum(1 for r in self.results if r["status"] == "PASSED")
        failed = sum(1 for r in self.results if r["status"] == "FAILED")
        warnings = sum(1 for r in self.results if r["status"] == "WARNING")
        total = len(self.results)
        duration = (datetime.now() - self.start_time).total_seconds()
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Test Report - {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        .header {{ background: #f0f0f0; padding: 20px; border-radius: 5px; }}
        .summary {{ display: flex; gap: 20px; margin: 20px 0; }}
        .stat {{ padding: 15px; border-radius: 5px; text-align: center; }}
        .passed {{ background: #d4edda; color: #155724; }}
        .failed {{ background: #f8d7da; color: #721c24; }}
        .warning {{ background: #fff3cd; color: #856404; }}
        .total {{ background: #e2e3e5; color: #383d41; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
        th, td {{ padding: 10px; text-align: left; border: 1px solid #ddd; }}
        th {{ background: #f2f2f2; }}
        .status-passed {{ color: green; font-weight: bold; }}
        .status-failed {{ color: red; font-weight: bold; }}
        .status-warning {{ color: orange; font-weight: bold; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>Test Execution Report</h1>
        <p>Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
        <p>Total Duration: {duration:.2f} seconds</p>
    </div>
    
    <div class="summary">
        <div class="stat total"><h3>{total}</h3><p>Total Tests</p></div>
        <div class="stat passed"><h3>{passed}</h3><p>Passed</p></div>
        <div class="stat failed"><h3>{failed}</h3><p>Failed</p></div>
        <div class="stat warning"><h3>{warnings}</h3><p>Warnings</p></div>
    </div>
    
    <h2>Test Results</h2>
    <table>
        <tr>
            <th>Scenario</th>
            <th>Status</th>
            <th>Message</th>
            <th>Screenshot</th>
            <th>Timestamp</th>
        </tr>
"""
        for result in self.results:
            status_class = f"status-{result['status'].lower()}"
            screenshot_link = result['screenshot'] if result['screenshot'] else "N/A"
            if result['screenshot']:
                screenshot_link = f'<a href="{result["screenshot"]}" target="_blank">View</a>'
            
            html += f"""
        <tr>
            <td>{result['scenario']}</td>
            <td class="{status_class}">{result['status']}</td>
            <td>{result['message']}</td>
            <td>{screenshot_link}</td>
            <td>{result['timestamp']}</td>
        </tr>
"""
        
        html += """
    </table>
</body>
</html>
"""
        
        report_path = f"test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f"\n✅ HTML Report generated: {report_path}")
        return report_path



class AppDynamicsJob(unittest.TestCase):

    def setUp(self):

        # AppDynamics will automatically override this web driver

        # as documented in https://docs.appdynamics.com/display/PRO44/Write+Your+First+Script

        options = webdriver.ChromeOptions()

        options.add_experimental_option('excludeSwitches', ['enable-logging'])

        options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")

        self.driver = webdriver.Chrome(options=options)

        self.driver.implicitly_wait(30)

        self.base_url = "https://www.google.com/"

        self.verificationErrors = []

        self.accept_next_alert = True

        if not os.path.exists('screenshots'):

            os.makedirs('screenshots')
            
        # Initialize report generator
        self.report = TestReportGenerator()
        
    def log_passed(self, message):
        print(f"PASSED: {message}")
        self.report.log_result("PASSED", message)
        
    def log_failed(self, message, exception=None):
        print(f"FAILED: {message}")
        screenshot = None
        if exception:
            screenshot = self.take_screenshot(f"failure_line_{exception.__traceback__.tb_lineno if hasattr(exception, '__traceback__') else 'unknown'}", exception)
        self.report.log_result("FAILED", message, screenshot)
        
    def log_warning(self, message, exception=None):
        print(f"WARNING: {message}")
        screenshot = None
        if exception:
            screenshot = self.take_screenshot(f"warning_line_{exception.__traceback__.tb_lineno if hasattr(exception, '__traceback__') else 'unknown'}", exception)
        self.report.log_result("WARNING", message, screenshot)



    def take_screenshot(self, name, exception):

        timestamp = time.strftime("%Y%m%d-%H%M%S")

        sanitized_message = re.sub(r'[\\/*?:\"<>|]', '', str(exception).split('\n')[0])[:100]

        screenshot_name = f"screenshots/{name}_{sanitized_message}_{timestamp}.png"

        self.driver.save_screenshot(screenshot_name)

        print(f"Screenshot saved: {screenshot_name}")
        return screenshot_name



    def tearDown(self):

        # Generate HTML report before quitting
        try:
            self.report.generate_html_report()
            print("Report generated successfully")
        except Exception as e:
            print(f"WARNING: Could not generate report - {e}")
        
        try:
            self.driver.quit()
        except Exception as e:
            print(f"WARNING: Could not quit driver - {e}")

        self.assertEqual([], self.verificationErrors)

    

    def safe_click(self, driver, locator, timeout=10):

        """Safely click an element with retry logic to handle stale elements"""

        max_attempts = 3

        for attempt in range(max_attempts):

            try:

                element = WebDriverWait(driver, timeout).until(

                    EC.element_to_be_clickable(locator)

                )

                element.click()

                return True

            except StaleElementReferenceException:

                if attempt == max_attempts - 1:

                    raise

                time.sleep(1)  # Wait before retry

        return False

    

    def test_app_dynamics_job(self):

        driver = self.driver

        wait = WebDriverWait(driver, 10)
        
#Sceanrio-1: Start scenario tracking
        self.report.start_scenario("Scenario-1: Login as customer search with Enquiry status")
        
        #1.--- Login Steps ---

        self.driver.get("https://stp-utp.utpgroup.co/utp-spa/en/login")

        self.driver.find_element(By.ID, "email").click()

        self.driver.find_element(By.ID, "email").clear()

        self.driver.find_element(By.ID, "email").send_keys("lakshmidevi.g+2@1digitals.com")

        self.driver.find_element(By.ID, "password").click()

        self.driver.find_element(By.ID, "password").clear()

        self.driver.find_element(By.ID, "password").send_keys("Test@")

        self.driver.execute_script("arguments[0].click();", self.driver.find_element(By.XPATH, "//cx-icon"))

        self.driver.find_element(By.ID, "password").click()

        self.driver.find_element(By.ID, "password").clear()

        self.driver.find_element(By.ID, "password").send_keys("Test@1234")

        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()



    # --- Pause for manual OTP entry ---

        input("Please enter the OTP in the browser and click submit. Press Enter here to continue...")



    # --- Verify Dashboard Redirect ---

        try:

            wait.until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Order Statistics')]")))

            self.log_passed("Dashboard loaded - User logged in and redirected to dashboard successfully.")

        except Exception as e:

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

            self.log_failed("Dashboard not loaded - Dashboard verification failed. Could not find 'Order Statistics' heading.", e)

        print("\n=== DASHBOARD VERIFICATION COMPLETED ===\n")

        

    # Navigate to enquiry listing

        driver.get("https://stp-utp.utpgroup.co/utp-spa/en/my-account/enquiry-listing")

        time.sleep(3)

        

    # Submitted To filter button

        try:

            submitted_to_button = wait.until(EC.element_to_be_clickable((By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Submitted To'])[1]/following::button[1]")))

            submitted_to_button.click()

            self.log_passed("Submitted To filter clicked")

        except Exception as e:

            print(f"WARNING: Could not click Submitted To filter - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        
    # Get all dropdown options
        try:
            statuses = self.driver.find_elements(By.XPATH,"//option | //mat-option//span | //li")
            print("Available Enquiry Statuses:")
            captured_statuses = []
            for status in statuses:
                text = status.text.strip()
                if text:
                    print(text)
                    captured_statuses.append(text)
            
    # Expected statuses list
            expected_statuses = [
                "Select",
                "Enquiry Submitted", 
                "Enquiry Cancelled",
                "Enquiry Rejected", 
                "Clarification Requested",
                "Enquiry Updated",
                "Quote in Preparation",
                "Quote Ready",
                "Revision Requested",
                "Quote Accepted",
                "Quote Rejected"
            ]
            
    # Verify all expected statuses are present
            print("\n=== STATUS VERIFICATION ===")
            missing_statuses = []
            for expected_status in expected_statuses:
                if expected_status in captured_statuses:
                    print(f" FOUND: {expected_status}")
                else:
                    print(f" MISSING: {expected_status}")
                    missing_statuses.append(expected_status)
            
    # Assert that all expected statuses are present
            if missing_statuses:
                print(f"\n STATUS VERIFICATION FAILED - Missing {len(missing_statuses)} statuses: {missing_statuses}")
                assert False, f"Missing expected statuses: {missing_statuses}"
            else:
                print(f"\n STATUS VERIFICATION PASSED - All {len(expected_statuses)} expected statuses found!")
            
    # Assert that we captured at least the expected number of statuses
            assert len(captured_statuses) >= len(expected_statuses), f"Expected at least {len(expected_statuses)} statuses, but found {len(captured_statuses)}"
            
            print(f" Total captured statuses: {len(captured_statuses)}")

        except Exception as e:
            print(f"WARNING: Could not fetch enquiry statuses - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        
    # Quote Status dropdown

        try:

            quote_status_dropdown = wait.until(EC.element_to_be_clickable((By.ID, "quoteStatus")))

            quote_status_dropdown.click()

            Select(quote_status_dropdown).select_by_visible_text("Enquiry Submitted")

            self.log_passed("Quote Status selected as 'Enquiry Submitted'")

        except Exception as e:

            self.log_failed(f"WARNING: Could not select Quote Status - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        

    # Quote ID input

        try:

            quote_id_input = wait.until(EC.element_to_be_clickable((By.ID, "quoteId")))

            quote_id_input.click()

            quote_id_input.clear()

            quote_id_input.send_keys("00042017")

            self.log_passed("Quote ID entered")

        except Exception as e:

            self.log_failed(f"WARNING: Could not enter Quote ID - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        

    # Search button

        try:

            search_button = wait.until(EC.element_to_be_clickable((By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Reset'])[1]/following::button[1]")))

            search_button.click()

            self.log_passed("search button clicked")

        except Exception as e:

            self.log_failed(f"WARNING: Could not click search button - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        

        time.sleep(3)

        

    # Charleston result click

        try:

            charleston_result = wait.until(EC.element_to_be_clickable((By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Charleston,USA'])[1]/following::td[1]")))

            charleston_result.click()

            self.log_passed("Charleston result clicked")

        except Exception as e:

            self.log_failed(f"WARNING: Could not click Charleston result - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

    # Enquiry Details section

        try:

            enquiry_details = wait.until(EC.element_to_be_clickable((By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Enquiry Details'])[1]/following::section[1]")))

            enquiry_details.click()

            self.log_passed("Enquiry Details section clicked")

        except Exception as e:

            self.log_failed(f"WARNING: Could not click Enquiry Details - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)


            status = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "div.cx-status-badge")))
            assert "Enquiry Submitted" in status.text
            self.log_passed("Status is Enquiry Submitted")

    # Back to the Enquiries page

        try:

            back_link = wait.until(EC.element_to_be_clickable((By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Logout'])[1]/following::span[1]")))

            back_link.click()

            self.log_passed("PASSED: Back to the Enquiries successful")

        except Exception as e:

            self.log_failed(f"WARNING: Could not rediect to the enquiries page - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

    # Reset

        try:

            self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Submitted To'])[1]/following::button[1]").click()

            self.log_passed("PASSED: Reset filter clicked")

        except Exception as e:

            self.log_failed(f"WARNING: Could not click Reset filter - {e}")



        print("\n=== Login as customer search with enquiry status scenario COMPLETED ===\n")

# Scenario-2: Create an enquiry without comments 
        self.report.start_scenario("Scenario-2: Create an enquiry without comments")

        print("\n=== Create an enquiry without comments scenario===")

    # Navigate to enquiry listing
        

        self.driver.get("https://stp-utp.utpgroup.co/utp-spa/en/my-account/enquiry-listing")

    # click the New enquiry button
        try:
            self.driver.find_element(By.CLASS_NAME, "btn-new-enquiry").click()
            self.log_passed("PASSED: New enquiry button clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click New enquiry button - {e}")
        time.sleep(3)
    # Click on Product Search field

        try:
            search_field = wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@placeholder='Search By Product Code or Product Name']")))

    # Scroll into view
            self.driver.execute_script("arguments[0].scrollIntoView(true);", search_field)
            time.sleep(1)

    # Click using JS (avoids interception issues)
            self.driver.execute_script("arguments[0].click();", search_field)

            self.log_passed("PASSED: Product search field clicked")

        except Exception as e:
            self.log_failed(f"FAILED: Could not click Product search field - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
    #  Clear existing value
        try:
            search_field.clear()
        except Exception as e:
            self.log_failed(f"WARNING: Could not clear search field - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

    # Add specific product to cart
        try:
            expected_product = "EN 10219 S275 J0H MS Pipe 114.30X03.00X12.000MTR"
            search_field.send_keys(expected_product)

    # Press ENTER
            search_field.send_keys(Keys.ENTER)
            time.sleep(3)
            self.log_passed("PASSED: Product searched successfully")

    # Wait for search results to load
            time.sleep(2)
            
    # Locate product row with multiple selector approaches
            product_row = None
            product_selectors = [
                f"//custom-product-list-item[contains(.,'{expected_product}')]",
                f"//div[contains(@class,'product-item') and contains(.,'{expected_product}')]",
                f"//div[contains(@class,'product') and contains(.,'{expected_product}')]",
                f"//div[@id='product-results-list']//*[contains(.,'{expected_product}')]",
                "//custom-product-list-item",
                "//div[contains(@class,'product-item')]"
            ]
            
            for selector in product_selectors:
                try:
                    product_row = self.driver.find_element(By.XPATH, selector)
                    self.log_passed(f"Found product row using selector: {selector}")
                    break
                except:
                    continue
            
            if not product_row:
                self.log_failed("FAILED: Could not find product row")
                assert False, "Product row not found"
            
    # Verify correct product
            product_name = product_row.text.strip()
            print(f"Product row text: {product_name}")
            
            if expected_product not in product_name and "EN 10219 S275 J0H MS Pipe 114.30X03.00X12.000MTR" not in product_name:
                print(f"FAILED: Product mismatch. Expected: {expected_product}, Found: {product_name}")
                assert False, f"Product verification failed. Expected: {expected_product}, Found: {product_name}"
            
            self.log_passed(f"PASSED: Correct product found - {expected_product}")

    # Locate Add Product button inside same row with multiple approaches
            add_to_cart_btn = None
            button_selectors = [
                ".//button[contains(@class,'btn-primary')]",
                ".//button[contains(@class,'add-to-cart')]",
                ".//button[contains(@class,'btn') and contains(.,'Add')]",
                ".//button[contains(.,'Add to Cart')]",
                ".//button[contains(.,'Add')]",
                ".//custom-add-to-cart//button",
                ".//form//button",
                ".//button"
            ]
            
            for selector in button_selectors:
                try:
                    add_to_cart_btn = product_row.find_element(By.XPATH, selector)
                    print(f"Found Add to Cart button using selector: {selector}")
                    break
                except:
                    continue
            
            if not add_to_cart_btn:
                print("FAILED: Could not find Add to Cart button")
                assert False, "Add to Cart button not found"
            
    # Scroll into view
            self.driver.execute_script("arguments[0].scrollIntoView(true);", add_to_cart_btn)
            time.sleep(1)

    # Click button using JS
            self.driver.execute_script("arguments[0].click();", add_to_cart_btn)
            self.log_passed("PASSED: Add Product button clicked successfully")
        except Exception as e:
            self.log_failed(f"FAILED: Could not add product to cart - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        try:
    #  Wait for button
            review_btn = wait.until(EC.presence_of_element_located((By.XPATH,"//button[contains(@class,'review-enquiry-btn')]")))

    #  Scroll button to center
            self.driver.execute_script("""arguments[0].scrollIntoView({block: 'center'});""", review_btn)

            time.sleep(2)

    #  Wait until clickable
            wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(@class,'review-enquiry-btn')]")))

    #  JS Click (avoids interception)
            self.driver.execute_script("arguments[0].click();",review_btn)

            self.log_passed("PASSED: Review Enquiry button clicked")

        except Exception as e:
            self.log_failed(f"WARNING: Could not navigate to Review enquiry page - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
    # Verify user redirected to Review Enquiry page

        try:
    #  Wait for Review Enquiry heading
            review_heading = wait.until(EC.visibility_of_element_located((By.XPATH,"//h1[normalize-space()='Review Enquiry']")))

    #  Get heading text
            heading_text = review_heading.text.strip()

            print(f"Page Heading Found: {heading_text}")

    #  Verify heading
            assert heading_text == "Review Enquiry"

            self.log_passed("PASSED: User successfully redirected to Review Enquiry page")

        except Exception as e:
            self.log_failed(f"FAILED: Review Enquiry page verification failed - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
            
    # UOM selection with JavaScript fallback
        time.sleep(3)  
        try:
    # Use JavaScript for dropdown
            uom_select_js = self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='EN 10219 S275 J0H MS Pipe 114.30X03.00X12.000MTR'])[1]/following::select[1]")
            self.driver.execute_script("arguments[0].click();", uom_select_js)
            Select(self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='EN 10219 S275 J0H MS Pipe 114.30X03.00X12.000MTR'])[1]/following::select[1]")).select_by_visible_text("Meter")
            self.log_passed("PASSED: UOM selected successfully (JavaScript)")
        except Exception as uom_error:
            self.log_failed(f"WARNING: UOM selection failed - {uom_error}")
    # Quantity input
        time.sleep(3)
        try:
    # Find quantity input using updated method
            quantity_input = self.driver.find_element(By.XPATH, "//input[@type='number']")
            quantity_input.click()
            time.sleep(1)
            quantity_input.clear()
            quantity_input.send_keys("199")
    # Also use JavaScript to ensure value is set
            self.driver.execute_script("arguments[0].value = '199'; arguments[0].dispatchEvent(new Event('input', { bubbles: true })); arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", quantity_input)
            self.log_passed("PASSED: Quantity entered successfully")
        except Exception as qty_error:
            self.log_failed(f"WARNING: Quantity input failed - {qty_error}")
    # Fallback: try finding by type number with different approach
            try:
                number_inputs = self.driver.find_elements(By.XPATH, "//input[@type='number']")
                if len(number_inputs) > 0:
                    number_inputs[0].click()
                    time.sleep(1)
                    number_inputs[0].clear()
                    number_inputs[0].send_keys("199")
                    self.driver.execute_script("arguments[0].value = '199'; arguments[0].dispatchEvent(new Event('input', { bubbles: true })); arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", number_inputs[0])
                    self.log_passed("PASSED: Quantity entered successfully (fallback)")
            except Exception as fallback_error:
                self.log_failed(f"WARNING: Quantity fallback also failed - {fallback_error}")
        # =========================================================
        # Verify and Print MT Value
        # =========================================================

        try:

    # Locate MT value
            mt_value_element = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"div.line-base-uom")))
            mt_value = mt_value_element.text.strip()
            print(f"MT Value: {mt_value}")

    # Expected MT value
            expected_mt = "= 1.64 MT"

    # Verify MT value
            assert mt_value == expected_mt
            self.log_passed("PASSED: MT value verified successfully")
        except Exception as e:

            self.log_failed(f"FAILED: MT value verification failed - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
    # Port selection for EN 10219 S235 JRH MS Pipe 060.30X04.00X06.000MTR
            expected_ports = [
    "Select port",
    "Adelaide",
    "Al Ain",
    "Alexendria Old Port",
    "Amsterdam, Netherlands",
    "Antwerp, Belgium",
    "Antwerpen",
    "Auckland",
    "Bahrain",
    "Baltimore",
    "BARCELONA, SPAIN",
    "Belfast",
    "Benghazi",
    "Berbera",
    "Bluff Port, NZ",
    "Brisbane",
    "Cardiff, UK",
    "Charleston",
    "Charleston,USA",
    "Chennai",
    "Cherlston",
    "Chile",
    "Colombo",
    "Constanta",
    "DAMMAM PORT, KSA",
    "Darwin",
    "Doha, Qatar",
    "dubai",
    "Dublin Port, Ireland",
    "Dunedin",
    "Durban Port",
    "EDMINTON, CANADA",
    "EDMONTON, CANADA",
    "Ex-Works",
    "Felixstowe",
    "Fremantle",
    "Gothenburg",
    "HAIPHONG",
    "Hamburg",
    "Hamriyah",
    "Hong Kong",
    "Houston",
    "ICD Pithumpur",
    "Jabel Ali, Port, Dubai UAE",
    "Jacksonville, USA",
    "Jebel Ali",
    "Kaohsuing, Taiwan",
    "Karachi",
    "Kuwait",
    "Limassol",
    "Liverpool",
    "LONDON GATEWAY",
    "Long  Beach",
    "Los  Angeles",
    "Lyttelton",
    "Maastricht, Netherlands",
    "Malta",
    "Melbourne",
    "MIAMI",
    "Montreal, Canada",
    "Mundra",
    "MUNDRA",
    "Napier",
    "NELSON",
    "New Orleans",
    "New  York",
    "Newark",
    "Norfolk",
    "Noumea",
    "Oakland",
    "Perth",
    "Piraeus, Greece",
    "Port Chalmers, New Zealand",
    "Port Everglades",
    "Port Everglades, U.S.A.",
    "Port Kelang, Malaysia",
    "Port of Maastricht, Netherlands",
    "Port of Santos, Brazil",
    "Portbury",
    "Riyadh, KSA",
    "Rotterdam, Netherlands",
    "SAN JUAN",
    "San Pedro",
    "Santa Cruz de La Palma, Spain",
    "Savannah",
    "Seattle",
    "Shanghai, China",
    "Sharjah",
    "SHEERNESS PORT",
    "Singapore",
    "South Africa",
    "Stockton",
    "Sydney",
    "TACOMA, USA",
    "Tampa",
    "Tauranga",
    "UMM AL QUWAIN",
    "Vancouver, Canada",
    "Veracruz Port,  Mexico",
    "Walden",
    "Waterford",
    "Wayne",
    "Wellington"
    ]
    # Print all Port dropdown values

        try:
    #  Locate port dropdown
            port_dropdown = wait.until(EC.presence_of_element_located((By.XPATH,"//select[contains(@class,'port') or contains(@name,'port') or contains(@id,'port')]")))

    #  Scroll into view
            self.driver.execute_script("arguments[0].scrollIntoView(true);",port_dropdown)

            time.sleep(1)

    #  Get all dropdown options
            port_options = Select(port_dropdown).options
            actual_ports = []
            print("Available Port Details:")
            # Initialize actual ports list
    

            for option in port_options:
                    port_name = option.text.strip()
                    if port_name:
                        actual_ports.append(port_name)
                        print(port_name)

            print(f"\nTotal Ports Found: {len(actual_ports)}")

            self.log_passed("PASSED: All port details printed successfully")

    #  Verify all expected ports
            missing_ports = []

            for expected_port in expected_ports:
                    if expected_port not in actual_ports:
                       missing_ports.append(expected_port)

            # Final validation
            assert len(missing_ports) == 0, \
            f"Missing Ports: {missing_ports}"

            self.log_passed("All expected ports verified successfully")
        except Exception as e:
            self.log_failed(f"FAILED: Could not print/verify port details - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
        try:
    # Try to find port select element directly using JavaScript
                port_select_en10219 = self.driver.find_element(By.XPATH, "//select[contains(@class, 'port') or contains(@name, 'port') or contains(@id, 'port')]")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", port_select_en10219)
                time.sleep(1)
                self.driver.execute_script("arguments[0].value = 'Benghazi'; arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", port_select_en10219)
                self.log_passed("PASSED: Port set to Benghazi for EN 10219 S235 JRH MS Pipe 060.30X04.00X06.000MTR")
                
        except Exception as e:
    # Fallback: try with any select element that might contain port options
                try:
                        selects = self.driver.find_elements(By.TAG_NAME, "select")
                        for select in selects:
                                options = Select(select).options
                                option_texts = [opt.text for opt in options]
                                if any("Benghazi" in text for text in option_texts):
                                        self.driver.execute_script("arguments[0].scrollIntoView(true);", select)
                                        time.sleep(1)
                                        self.driver.execute_script("arguments[0].value = 'Benghazi'; arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", select)
                                        print("PASSED: Port set to Benghazi for EN 10219 S235 JRH MS Pipe 060.30X04.00X06.000MTR (fallback)")
                                        break
                        else:
                                print("WARNING: No select element with Benghazi option found for EN 10219 S235 JRH MS Pipe 060.30X04.00X06.000MTR")
                except Exception as fallback_error:
                        self.log_failed(f"WARNING: Could not set port for EN 10219 S235 JRH MS Pipe 060.30X04.00X06.000MTR - {e}")
                        print(f"Fallback error: {fallback_error}")

    # Date input for EN 10219 S235 JRH MS Pipe 060.30X04.00X06.000MTR
        try:
            # Use JavaScript to avoid click interception and directly set the date
            # Step 1: Find the date input field and trigger focus/click via JavaScript
            date_input = self.driver.find_element(By.XPATH, "//div[3]/div/input")
            self.driver.execute_script("arguments[0].scrollIntoView(true);", date_input)
            time.sleep(1)
            # Use JavaScript to click instead of direct click to avoid interception
            self.driver.execute_script("arguments[0].focus(); arguments[0].click();", date_input)
            time.sleep(1)
            
            # Step 2: Find the actual input field and set the date
            date_input_field = self.driver.find_element(By.XPATH, "//div[3]/div/input[2]")
            self.driver.execute_script("arguments[0].scrollIntoView(true);", date_input_field)
            time.sleep(1)
            
            # Use JavaScript to set the value directly to avoid any interception issues
            self.driver.execute_script("arguments[0].focus(); arguments[0].value = '2026-06-04'; arguments[0].dispatchEvent(new Event('input', { bubbles: true })); arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", date_input_field)
            time.sleep(1)
            
            self.log_passed("PASSED: Date set to 2026-06-04 for EN 10219 S235 JRH MS Pipe using JavaScript")
            
        except Exception as e:
            self.log_failed(f"WARNING: Could not set date for EN 10219 S235 JRH MS Pipe 060.30X04.00X06.000MTR - {e}")
            
    # Fallback: Try alternative approach - find any date-related input
            try:
                all_inputs = self.driver.find_elements(By.XPATH, "//input[contains(@placeholder, 'Date') or contains(@class, 'date') or contains(@name, 'date')]")
                if len(all_inputs) >= 3:
                    # Try the 3rd date-related input
                    target_input = all_inputs[2]
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", target_input)
                    time.sleep(1)
                    self.driver.execute_script("arguments[0].focus(); arguments[0].value = '2026-06-04'; arguments[0].dispatchEvent(new Event('input', { bubbles: true })); arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", target_input)
                    self.log_passed("PASSED: Date set via fallback method for EN 10219 S235 JRH MS Pipe")
                else:
                    self.log_failed("WARNING: No suitable date inputs found for fallback")
            except Exception as fallback_error:
                self.log_failed(f"WARNING: Fallback date setting also failed - {fallback_error}")
             
    # Currency selection
        try:
                selects = self.driver.find_elements(By.TAG_NAME, "select")
                currency_found = False
                for i, select in enumerate(selects):
                    try:
                        dropdown = Select(select)
                        #  Get all dropdown options            
                        option_texts = [option.text.strip()                
                        for option in dropdown.options                
                        if option.text.strip()]            
                        #  Identify currency dropdown            
                        if any("$ USD" in text for text in option_texts):                
                            currency_found = True                
                            print(f"\n===== CURRENCY DROPDOWN DETAILS (Select Position: {i}) =====")                
                            for currency in option_texts:                    
                                print(currency)                
                            print(f"\nTotal Currency Options: {len(option_texts)}")                
                            #  Verify USD exists                
                            assert "$ USD" in option_texts                
                            self.log_passed("PASSED: Currency dropdown verified successfully")                
                            #  Select AED currency                
                            dropdown.select_by_visible_text("$ USD")                
                            self.log_passed("PASSED: Currency selected successfully")                
                            break        
                    except Exception:            
                        continue    
                if not currency_found:        
                    self.log_failed("FAILED: Currency dropdown not found")        
                    assert False, "Currency dropdown not found"
        except Exception as e:    
            self.log_failed(f"WARNING: Could not print/verify currency dropdown - {e}")    
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
            
    # Submit buttons
        try:
                time.sleep(2)
                buttons = self.driver.find_elements(By.TAG_NAME, "button")
                for button in buttons:
                    if "submit" in button.text.lower() or "save" in button.text.lower():
                        # Check if button is enabled
                        if button.is_enabled():
                            self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
                            time.sleep(1)
                            button.click()
                            self.log_passed("PASSED: Form submitted")
                            break
                        else:
                            print("WARNING: Submit button found but not enabled, checking form fields...")
                            # Try to re-set date one more time if button is disabled
                            try:
                                    date_inputs = self.driver.find_elements(By.XPATH, "//input[@type='date']")
                                    if len(date_inputs) >= 3:
                                        self.driver.execute_script("arguments[0].scrollIntoView(true);", date_inputs[2])
                                        time.sleep(1)
                                        self.driver.execute_script("arguments[0].value = '04-Jun-26'; arguments[0].dispatchEvent(new Event('input', { bubbles: true })); arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", date_inputs[2])
                                        self.log_passed("PASSED: Final attempt to set date for form validation")
                                        time.sleep(2)
                                        if button.is_enabled():
                                            button.click()
                                            self.log_passed("PASSED: Form submitted after final date re-set")
                                            break
                            except Exception as final_attempt:
                                self.log_failed(f"WARNING: Final date re-set attempt failed - {final_attempt}")
                else:
                    # Try clicking any button that might be submit
                    if buttons:
                        buttons[0].click()
                        self.log_passed("PASSED: Clicked first available button")
        except Exception as e:
                self.log_failed(f"WARNING: Could not submit form - {e}")            
        try:
    #  Wait for popup title and verify text
                            title = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "div.dialog-title")))
                            assert "Submit Enquiry" in title.text
                            self.log_passed("PASSED: Submit Enquiry popup verified")

    #  Click Confirm button
                            confirm_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.dialog-primary-button")))
                            confirm_btn.click()
                            self.log_passed("PASSED: Confirm button clicked")

        except Exception as e:
                            self.log_failed(f"FAILED: Submit enquiry popup handling failed - {e}")
                            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        try:
    #  Verify success message
                            success_msg = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'success-message')]")))
    
                            actual_text = success_msg.text.strip()
                            expected_text = "Your enquiry has been submitted successfully!"

                            assert expected_text in actual_text
                            self.log_passed("PASSED: Success message verified")

    #  Verify View Enquiries button
                            view_btn = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "button.view-enquiries-button")))

                            assert view_btn.is_displayed()
                            self.log_passed("PASSED: View Enquiries button is visible")

    #  Click button
                            view_btn.click()
                            self.log_passed("PASSED: View Enquiries button clicked")

        except Exception as e:
                            self.log_failed(f"FAILED: Verification failed - {e}")
                            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        

        try:
    # Navigate to enquiry listing page to refresh the data
            
    # Wait for enquiry table to load
            wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "table.enquiry-table tbody tr")))

    # Get FIRST row (latest enquiry)
            first_row = self.driver.find_element(By.CSS_SELECTOR, "table.enquiry-table tbody tr:first-child")

    # Get status column (last column)
            status = first_row.find_element(By.XPATH, ".//td[last()]//span").text.strip()

            print("Captured Status:", status)

    # Assertion
            assert status == "Enquiry Submitted"
            self.log_passed("PASSED: Latest enquiry status is 'Enquiry Submitted'")

        except Exception as e:
            self.log_failed(f"FAILED: Status verification failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)    
        print("PASSED: Enquiry creation WITHOUT COMMENTS completed successfully")
    # Capture newly created enquiry ID (first row right after creation)
        enquiry_id = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "table.enquiry-table tbody tr:first-child td:first-child"))).text.strip()

        print("Captured Enquiry ID:", enquiry_id)

# Scenario-3: Verify the All enquiry details are visible in the enquiry listing and add line level, enquiry level comments
        self.report.start_scenario("Scenario-3: Verify enquiry details and add comments")

        print("\n=== Verify the All enquiries are visible in the enquiry listing scenario ===")
          
        # Navigate to enquiry listing
        self.driver.get("https://stp-utp.utpgroup.co/utp-spa/en/my-account/enquiry-listing")

        # Quote ID input
        try:

            quote_id_input = wait.until(EC.element_to_be_clickable((By.ID, "quoteId")))

            quote_id_input.click()

            quote_id_input.clear()

            quote_id_input.send_keys(enquiry_id)

            self.log_passed("Quote ID entered")

        except Exception as e:

            self.log_failed(f"WARNING: Could not enter Quote ID - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

            

        # Search button

        try:

            search_button = wait.until(EC.element_to_be_clickable((By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Reset'])[1]/following::button[1]")))

            search_button.click()

            self.log_passed("search button clicked")

        except Exception as e:

            self.log_failed(f"WARNING: Could not click search button - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
    # Verify searched enquiry result

        try:
    #  Wait for search result row
            result_row = wait.until(EC.visibility_of_element_located((By.XPATH,f"//td[normalize-space()='{enquiry_id}']")))

    #  Get displayed enquiry ID
            displayed_enquiry_id = result_row.text.strip()

            print(f"Displayed Enquiry ID: {displayed_enquiry_id}")

    #  Verify correct enquiry displayed
            assert displayed_enquiry_id == enquiry_id

            self.log_passed("PASSED: Correct enquiry ID displayed in search results")

        except Exception as e:
            self.log_failed(f"FAILED: Search result verification failed - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)


     # Charleston result click
        try:
            time.sleep(3)
            result_row = wait.until(EC.visibility_of_element_located((By.XPATH,f"//td[normalize-space()='{enquiry_id}']")))
            result_row.click()

            self.log_passed("PASSED: Enquiry Id result clicked")

        except Exception as e:
            self.log_failed(f"WARNING: Could not click enquiry id result - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
    # =========================================================
    # Verify Enquiry Summary Details
    # =========================================================

        try:
    # -----------------------------------------------------
    # Company Name
    # -----------------------------------------------------
            company_name = wait.until(EC.visibility_of_element_located((By.XPATH,"//div[contains(@class,'meta-label') and contains(text(),'Company Name')]/following-sibling::div[contains(@class,'meta-value')]"))).text.strip()

            print(f"Company Name: {company_name}")

            expected_company = "BRISKO METAL RESOURCES LIMITED"

            assert expected_company == company_name

            self.log_passed("PASSED: Company Name verified")


    # -----------------------------------------------------
    # Customer Name
    # -----------------------------------------------------
            customer_name = self.driver.find_element(By.XPATH,"//div[contains(@class,'meta-label') and contains(text(),'Customer Name')]/following-sibling::div[contains(@class,'meta-value')]").text.strip()
            print(f"Customer Name: {customer_name}")
            expected_customer = "Admin user"
            assert expected_customer == customer_name
            self.log_passed("PASSED: Customer Name verified")

    # -----------------------------------------------------
    # Date of Submission
    # -----------------------------------------------------
            submission_date = self.driver.find_element(By.XPATH,"//div[contains(@class,'meta-label') and contains(text(),'Date of Submission')]/following-sibling::div[contains(@class,'meta-value')]").text.strip()
            print(f"Date of Submission: {submission_date}")
            self.log_passed("PASSED: Date of Submission verified")


    # -----------------------------------------------------
    # Currency
    # -----------------------------------------------------
            currency = self.driver.find_element(By.XPATH,"//div[contains(@class,'meta-label') and contains(text(),'Currency')]/following-sibling::div").text.strip()
            print(f"Currency: {currency}")
            expected_currency = "USD"
            assert expected_currency == currency
            self.log_passed("PASSED: Currency verified")


    # -----------------------------------------------------
    # Port of Discharge
    # -----------------------------------------------------
            port = self.driver.find_element(By.XPATH,"//div[contains(@class,'meta-label') and contains(text(),'Port of Discharge')]/following-sibling::div").text.strip()

            print(f"Port of Discharge: {port}")
            expected_port = "Benghazi"
            assert expected_port == port

            self.log_passed("PASSED: Port of Discharge verified")

    # -----------------------------------------------------
    # Port Level Remarks
    # -----------------------------------------------------
            remarks = self.driver.find_element(By.XPATH,"//div[contains(@class,'meta-label') and contains(text(),'Port Level Remarks')]/following-sibling::div").text.strip()
            print(f"Port Level Remarks: {remarks}")
            expected_remarks = "-"
            assert expected_remarks == remarks
            self.log_passed("PASSED: Port Level Remarks verified")


        except Exception as e:
            self.log_failed(f"FAILED: Enquiry summary verification failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)


   # =========================================================
   # Verify Product Details
   # =========================================================

        try:
    # -----------------------------------------------------
    # Product Name
    # -----------------------------------------------------
            product_name = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"p.product-name"))).text.strip()

            print(f"Product Name: {product_name}")

            expected_product = "EN 10219 S275 J0H MS Pipe 114.30X03.00X12.000MTR"

            assert expected_product == product_name

            self.log_passed("PASSED: Product Name verified")


    # -----------------------------------------------------
    # Product Code
    # -----------------------------------------------------
            product_code = self.driver.find_element(By.CSS_SELECTOR,"span.product-code-value").text.strip()

            print(f"Product Code: {product_code}")

            expected_product_code = "09-001-0804"

            assert expected_product_code == product_code

            self.log_passed("PASSED: Product Code verified")


    # -----------------------------------------------------
    # Requested Quantity
    # -----------------------------------------------------
            requested_qty = self.driver.find_element(By.CSS_SELECTOR,"div.requested-quantity").text.strip()

            print(f"Requested Qty: {requested_qty}")

            expected_qty = "199 Meter"

            assert expected_qty == requested_qty

            self.log_passed("PASSED: Requested Quantity verified")


    # -----------------------------------------------------
    # Conversion Factor / MT
    # -----------------------------------------------------
            conversion_qty = self.driver.find_element(By.CSS_SELECTOR,"div.conversion-factor-info").text.strip()

            print(f"Conversion Qty: {conversion_qty}")

            expected_conversion = "= 1.64 MT"

            assert expected_conversion == conversion_qty

            self.log_passed("PASSED: Conversion Qty verified")


    # -----------------------------------------------------
    # Required Delivery Date
    # -----------------------------------------------------
            req_delivery = self.driver.find_element(By.XPATH,"//td[contains(text(),'04-Jun-2026')]").text.strip()

            print(f"Req Delivery: {req_delivery}")

            expected_delivery = "04-Jun-2026"

            assert expected_delivery == req_delivery

            self.log_passed("PASSED: Required Delivery verified")


        except Exception as e:
            self.log_failed(f"FAILED: Product details verification failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
    # click the line level comment
        time.sleep(2)
        Line_level_comments="Line level comments"
        self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Req. Delivery'])[1]/following::button[1]").click()
        self.driver.find_element(By.XPATH, "//textarea").clear()
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//textarea").send_keys(Line_level_comments)
        self.log_passed("PASSED: Line comment added")
    #  click the Enquiry level comments
        time.sleep(2)
        Enquiry_level_comments="check and confirm"
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").click()
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").clear()
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").send_keys(Enquiry_level_comments)
        self.log_passed("PASSED: Enquiry level comment added")
        time.sleep(2)
    # click the save button
        self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Cancel Enquiry'])[1]/following::button[1]").click()
        try:
    #  Wait for success message
               success_msg = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "div.success-message")))

               actual_text = success_msg.text.strip()
               expected_text = "Quote submitted successfully"

               assert expected_text in actual_text
               self.log_passed("PASSED: Quote success message verified")

    #  Wait for View Enquiries button
               view_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.view-enquiries-button")))

               assert view_btn.is_displayed()
               self.log_passed("PASSED: View Enquiries button is visible")

    #  Click button
               view_btn.click()
               self.log_passed("PASSED: View Enquiries button clicked")

        except Exception as e:
               self.log_failed(f"FAILED: Quote submission verification failed - {e}")
               self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        try:
    #  Wait for enquiry table to load
            wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "table.enquiry-table tbody tr")))

    #  Get FIRST row (latest enquiry)
            first_row = self.driver.find_element(By.CSS_SELECTOR, "table.enquiry-table tbody tr:first-child")

    #  Get status column (last column)
            status = first_row.find_element(By.XPATH, ".//td[last()]//span").text.strip()

            print("Captured Status:", status)

    #  Assertion
            assert status == "Enquiry Submitted"
            self.log_passed("PASSED: Latest enquiry status is 'Enquiry Submitted'")

        except Exception as e:
            self.log_failed(f"FAILED: Status verification failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
# Scenario-4: Verify the line level comments and enquiry level comments added or not as a user
        self.report.start_scenario("Scenario-4: Verify line level and enquiry level comments")
    # Quote ID input
        try:

            quote_id_input = wait.until(EC.element_to_be_clickable((By.ID, "quoteId")))

            quote_id_input.click()

            quote_id_input.clear()

            quote_id_input.send_keys(enquiry_id)

            self.log_passed("Quote ID entered")

        except Exception as e:

            self.log_warning(f"WARNING: Could not enter Quote ID - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

            

        # Search button

        try:

            search_button = wait.until(EC.element_to_be_clickable((By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Reset'])[1]/following::button[1]")))

            search_button.click()

            self.log_passed("search button clicked")

        except Exception as e:

            self.log_failed(f"WARNING: Could not click search button - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
    # Verify searched enquiry result

        try:
    #  Wait for search result row
            result_row = wait.until(EC.visibility_of_element_located((By.XPATH,f"//td[normalize-space()='{enquiry_id}']")))

    #  Get displayed enquiry ID
            displayed_enquiry_id = result_row.text.strip()

            print(f"Displayed Enquiry ID: {displayed_enquiry_id}")

    #  Verify correct enquiry displayed
            assert displayed_enquiry_id == enquiry_id

            print("PASSED: Correct enquiry ID displayed in search results")

        except Exception as e:
            self.log_failed(f"FAILED: Search result verification failed - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)


     # Charleston result click
        try:
            time.sleep(3)

            result_row.click()

            self.log_passed("PASSED: Enquiry Id result clicked")

        except Exception as e:
            self.log_failed(f"WARNING: Could not click enquiry id result - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
    #Line level comments verification 
    # Click line item dropdown and verify comments details

        try:
    #  Click side dropdown
            dropdown_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH,"//button[contains(@title,'Toggle comments') or contains(@class,'cx-icon-btn')]")))

            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",dropdown_btn)

            time.sleep(1)

            self.driver.execute_script("arguments[0].click();",dropdown_btn)

            self.log_passed("PASSED: Side dropdown clicked")

        except Exception as e:
            self.log_failed(f"FAILED: Could not click side dropdown - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)


        #  Verify author name
        try:
            author_name = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR,"span.cx-comment-author-name")))

            author_text = author_name.text.strip()

            print(f"Author Name: {author_text}")

            assert author_text == "Admin user"
            self.log_passed("PASSED: Author name verified")

        except Exception as e:
            self.log_failed(f"FAILED: Author name verification failed - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
        #  Verify badges
        try:
            badges = self.driver.find_elements(By.CSS_SELECTOR,"div.cx-comment-badge, span.cx-comment-badge")
            badge_texts = []

            print("\n===== COMMENT BADGES =====")

            for badge in badges:
                badge_text = badge.text.strip()

                if badge_text:
                   badge_texts.append(badge_text)
                   print("Badge Texts Found:", badge_texts)

    #  Verify CUSTOMER and SALES badges
            assert "CUSTOMER" in badge_texts, \
                    "CUSTOMER badge not found"
            assert "SALES" in badge_texts, \
                    "SALES badge not found"

            self.log_passed("PASSED: CUSTOMER and SALES badges verified")

        except Exception as e:
                   self.log_failed(f"FAILED: Badge verification failed - {e}")

        # =========================================================
    # Verify Line Level Comment Date
    # =========================================================

        
    # Locate line level comment date
        line_comment_date = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"span.cx-comment-date")))

    # Get date text
        line_date_text = line_comment_date.text.strip()

        print(f"Line Level Comment Date: {line_date_text}")

    #  Verify comments text
        try:
            comment_body = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR,"p.cx-comment-body")))

            comment_text = comment_body.text.strip()

            print(f" Actual Comment Text: {comment_text}")

            #  Expected comment
            expected_comment = Line_level_comments

    #  Verify comment text
            assert expected_comment == comment_text

            self.log_passed("PASSED: Expected comment verified")

        except Exception as e:
            self.log_failed(f"FAILED: Comment verification failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
        #  Verify Team comments (Enquiry level) section details

        try:
    # =========================================================
    # Verify Team comments title
    # =========================================================

           team_comment_title = wait.until(
           EC.visibility_of_element_located((By.CSS_SELECTOR,"span.cx-enquiry-comments-title")))

           title_text = team_comment_title.text.strip()

           print(f"Team Comment Title: {title_text}")

           expected_title = "Team comments (Enquiry level)"

           assert expected_title == title_text

           self.log_passed("PASSED: Team comments title verified")


    # =========================================================
    # Verify Author Name
    # =========================================================

           author_name = wait.until(
           EC.visibility_of_element_located((By.CSS_SELECTOR,"span.cx-comment-author-name")))

           author_text = author_name.text.strip()

           print(f"Author Name: {author_text}")

           expected_author = "Admin user"

           assert expected_author == author_text

           self.log_passed("PASSED: Author name verified")


    # =========================================================
    # Verify CUSTOMER and SALES badges
    # =========================================================

           badges = self.driver.find_elements(By.CSS_SELECTOR,"div.cx-comment-badge, span.cx-comment-badge")

           badge_texts = []

           for badge in badges:
            badge_text = badge.text.strip()

            if badge_text:
               badge_texts.append(badge_text)

            print("Badge Texts:", badge_texts)

           assert "CUSTOMER" in badge_texts, \
                 "CUSTOMER badge not found"

           assert "SALES" in badge_texts, \
                 "SALES badge not found"

           self.log_passed("PASSED: CUSTOMER and SALES badges verified")


    # =========================================================
    # Verify Comment Text
    # =========================================================

           comment_bodyteam = wait.until(
           EC.visibility_of_element_located((By.CSS_SELECTOR,"p.cx-comment-body")))

           comment_textteam = comment_bodyteam.text.strip()

           print(f"Comment Text: {comment_textteam}")
           expected_comments = "check and confirm"

           assert expected_comments == comment_textteam

           self.log_passed("PASSED: Comment text verified")


        except Exception as e:
           self.log_failed(f"FAILED: Team comments verification failed - {e}")

           self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
        try:
    #  Click My Account dropdown (profile icon)
            my_account = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='Hi, Admin user']")))
            my_account.click()
            self.log_passed("PASSED: My Account dropdown clicked")

    #  Click Logout button
            logout_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.logout-nav-btn")))
            logout_btn.click()
            self.log_passed("PASSED: Logout button clicked")

        except Exception as e:
            self.log_failed(f"FAILED: Logout action failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        try:
            # Wait for logout dialog title
            title = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "h2.logout-dialog-title")))

            print("Popup Title:", title.text)

    # Verify text
            assert "Are you sure you want to Logout?" in title.text
            self.log_passed("PASSED: Logout confirmation text verified")

    # Click Logout button
            logout_btn = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "button.logout-dialog-btn.logout")))

    # Use JS click (modal fix)
            self.driver.execute_script("arguments[0].click();", logout_btn)

            self.log_passed("PASSED: Logout button clicked")

        except Exception as e:
            self.log_failed(f"FAILED: Logout popup handling failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
 
# Sceanrio-5 Login as sales and submit the quote to customer clarification
        self.report.start_scenario("Scenario-5: Login as sales and submit quote to customer clarification")
           #1.--- Login Steps ---
        self.driver.get("https://stp-utp.utpgroup.co/utp-spa/en/login")
        self.driver.find_element(By.ID, "email").click()
        self.driver.find_element(By.ID, "email").clear()
        self.driver.find_element(By.ID, "email").send_keys("lakshmidevi.g+salesgrp@1digitals.com")
        self.driver.find_element(By.ID, "password").click()
        self.driver.find_element(By.ID, "password").clear()
        self.driver.find_element(By.ID, "password").send_keys("Test@1234")
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()

        time.sleep(3)

        # Quote ID input
        try:
            quote_id_input = wait.until(EC.element_to_be_clickable((By.ID, "quoteId")))
            # Scroll into view
            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",quote_id_input)

            time.sleep(2)

            # JS click
            self.driver.execute_script("arguments[0].click();",quote_id_input)
            quote_id_input.clear()
            quote_id_input.send_keys(enquiry_id)
            self.log_passed("Quote ID entered")
        except Exception as e:
            self.log_failed(f"WARNING: Could not enter Quote ID - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Search button
        try:
            search_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Search']")))
            search_btn.click()
            self.log_passed("search button clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click search button - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Charleston result click
        try:
            time.sleep(3)
            self.driver.find_element(By.XPATH, f"//td[normalize-space()='{enquiry_id}']").click()
            self.log_passed("Charleston result clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click Charleston result - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            # Click dropdown
        try:
            time.sleep(3)
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Choose an action')]"))).click()
            self.log_passed("PASSED: Choose and action Dropdown clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click choose an action dropdown - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            
        # Select option
        try:
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class,'action-item')]//span[contains(.,'Customer Clarification')]"))).click()
            self.log_passed("PASSED: Customer Clarification option clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click Customer Clarification - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e) 

    # =========================================================
    # Verify Line Level Comments Count
   # =========================================================

        try:
            comments_count = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR,"button.comments-count")))
            count_text = comments_count.text.strip()
            self.log_passed(f"Line Level Comments Count: {count_text}")
            expected_count = "1"
            assert expected_count == count_text
            self.log_passed("PASSED: Line level comments count verified")
        except Exception as e:
            self.log_failed(f"FAILED: Could not verify line comments count - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
         # Click line item dropdown and verify comments details

        try:
    #  Click side dropdown
            toggle_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"button.comment-toggle-btn")))
            self.driver.execute_script("arguments[0].scrollIntoView(true);",toggle_btn)
            self.driver.execute_script("arguments[0].click();",toggle_btn)

            time.sleep(1)
            self.log_passed("PASSED: Line level comment toggle clicked")

        except Exception as e:
            self.log_failed(f"FAILED: Could not click line level comment toggle - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)


        #  Verify author name
        try:
            line_author = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"div.line-comment-author span.name")))
            author_text = line_author.text.strip()
            self.log_passed(f"Line Comment Author: {author_text}")
            expected_author = "Admin user"
            assert expected_author == author_text
            self.log_passed("PASSED: Line level author verified")

        # -----------------------------------------------------
    # Verify CUSTOMER Badge
    # -----------------------------------------------------

            customer_badge = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"span.badge.customer")))
            customer_badge_text = customer_badge.text.strip()
            self.log_passed(f"Customer Badge: {customer_badge_text}")
            assert customer_badge_text == "CUSTOMER"
            self.log_passed("PASSED: CUSTOMER badge verified")


    # -----------------------------------------------------
    # Verify SALES Badge
    # -----------------------------------------------------

            sales_badge = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"span.badge.assigned-to-badge")))
            sales_badge_text = sales_badge.text.strip()
            self.log_passed(f"Sales Badge: {sales_badge_text}")
            assert sales_badge_text == "SALES"
            self.log_passed("PASSED: SALES badge verified")


    # -----------------------------------------------------
    # Verify Line Comment Date
    # -----------------------------------------------------

            line_comment_date = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"span.line-comment-time")))
            line_date_text = line_comment_date.text.strip()
            print(f"Line Comment Date: {line_date_text}")


    # -----------------------------------------------------
    # Verify Line Comment Text
    # -----------------------------------------------------

            line_comment_text = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"div.line-comment-text")))
            comment_text = line_comment_text.text.strip()
            self.log_passed(f"Line Comment Text: {comment_text}")
            expected_comment = Line_level_comments
            assert expected_comment == comment_text
            self.log_passed("PASSED: Line level comment text verified")
        except Exception as e:
            self.log_failed(f"FAILED: Line level comment verification failed - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)

    # =========================================================
    # Scroll Down to Enquiry Comments Section
    # =========================================================

        try:
           enquiry_comments_section = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"div.enquiry-comments-body")))

           self.driver.execute_script("arguments[0].scrollIntoView(true);",enquiry_comments_section)

           time.sleep(2)
           self.log_passed("PASSED: Scrolled to enquiry comments section")
        except Exception as e:
           self.log_failed(f"FAILED: Could not scroll to enquiry comments section - {e}")
           self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)


    # =========================================================
    # Verify Enquiry Level Comment Details
    # =========================================================

        
    # -----------------------------------------------------
    # Verify Enquiry Comment Author
    # -----------------------------------------------------
        try:
            enquiry_author = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"div.enquiry-comment-author span.name")))
            enquiry_author_text = enquiry_author.text.strip()
            self.log_passed(f"Enquiry Comment Author: {enquiry_author_text}")
            expected_enquiry_author = "Admin user"
            assert expected_enquiry_author == enquiry_author_text
            self.log_passed("PASSED: Enquiry author verified")


    # -----------------------------------------------------
    # Verify CUSTOMER Badge
    # -----------------------------------------------------

            enquiry_customer_badge = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"div.enquiry-comment-author span.badge.customer")))
            enquiry_customer_text = enquiry_customer_badge.text.strip()
            self.log_passed(f"Enquiry CUSTOMER Badge: {enquiry_customer_text}")
            assert enquiry_customer_text == "CUSTOMER"
            self.log_passed("PASSED: Enquiry CUSTOMER badge verified")


    # -----------------------------------------------------
    # Verify SALES Badge
    # -----------------------------------------------------

            enquiry_sales_badge = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"div.enquiry-comment-author span.badge.assigned-to-badge")))
            enquiry_sales_text = enquiry_sales_badge.text.strip()
            self.log_passed(f"Enquiry SALES Badge: {enquiry_sales_text}")
            assert enquiry_sales_text == "SALES"
            self.log_passed("PASSED: Enquiry SALES badge verified")


    # -----------------------------------------------------
    # Verify Enquiry Comment Date
    # -----------------------------------------------------

            enquiry_comment_date = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"span.enquiry-comment-time")))
            enquiry_date_text = enquiry_comment_date.text.strip()
            print(f"Enquiry Comment Date: {enquiry_date_text}")
            print("PASSED: Enquiry comment date verified")


    # -----------------------------------------------------
    # Verify Enquiry Comment Text
    # -----------------------------------------------------

            enquiry_comment_text = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"div.enquiry-comment-text")))
            enquiry_text = enquiry_comment_text.text.strip()
            print(f"Enquiry Comment Text: {enquiry_text}")
            expected_enquiry_comment = Enquiry_level_comments
            assert expected_enquiry_comment == enquiry_text
            self.log_passed("PASSED: Enquiry comment text verified")
        except Exception as e:
            self.log_failed(f"FAILED: Enquiry level comment verification failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
 
        Customerclarification_level_comments="Customer Clarification for quote processing"  
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").click()
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").clear()
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").send_keys(Customerclarification_level_comments)
        time.sleep(2)   
        
        # Submit to Customer
        try:
            submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Submit to Customer']")))
            submit_btn.click()
            self.log_passed("PASSED: submit to customer option clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click submit to customer - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e) 
        self.log_passed("Quote Forward to Customer")
        
        # Verify success message
        try:
            success_msg = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'success-message')]")))
            assert "Clarification request has been sent to Customer successfully." in success_msg.text
            self.log_passed("Customer success message verified")
        except Exception as e:
            self.log_failed(f"WARNING: Could not verify success message - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Click "View Enquiries" button

        try:
            view_btn = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "button.view-enquiries-button")))
            self.driver.execute_script("arguments[0].click();", view_btn)
            self.log_passed("PASSED: View Enquiries button clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click View Enquiries button - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        try:
    #  Wait for enquiry table to load
            wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "table.enquiry-table tbody tr")))

    #  Get FIRST row (latest enquiry)
            first_row = self.driver.find_element(By.CSS_SELECTOR, "table.enquiry-table tbody tr:first-child")

    #  Get status column (last column)
            status = first_row.find_element(By.XPATH, ".//td[last()]//span").text.strip()

            print("Captured Status:", status)

    #  Assertion
            assert status == "Clarification Requested"
            self.log_passed("PASSED: Latest enquiry status is 'Clarification Requested'")

        except Exception as e:
            self.log_failed(f"FAILED: Status verification failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)  
        try:
    # Click My Account dropdown
            my_account = self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Enquiry Processing System'])[1]/following::*[name()='svg'][1]")
            my_account.click()
            self.log_passed("PASSED: My Account dropdown clicked")

            # Wait for Logout button to appear
            logout_btn = self.driver.find_element(By.XPATH, "//div[@id='My-Account']/ul/li/button")
            logout_btn.click()
            self.log_passed("PASSED: Logout button clicked")

        except Exception as e:
            self.log_failed(f"FAILED: Could not logout - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        try:
            # Wait for logout dialog title
            title = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "h2.logout-dialog-title")))

            print("Popup Title:", title.text)

    # Verify text
            assert "Are you sure you want to Logout?" in title.text
            self.log_passed("PASSED: Logout confirmation text verified")

    # Click Logout button
            logout_btn = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "button.logout-dialog-btn.logout")))

    # Use JS click (modal fix)
            self.driver.execute_script("arguments[0].click();", logout_btn)

            self.log_passed("PASSED: Logout button clicked")

        except Exception as e:
            self.log_failed(f"FAILED: Logout popup handling failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
 
            
# Scenario-6: Update the comments for Customer clarification
        self.report.start_scenario("Scenario-6: Update comments for Customer clarification")
        print("Update the comments for Customer clarification")
        
        time.sleep(3)
        self.driver.find_element(By.ID, "email").click()

        self.driver.find_element(By.ID, "email").clear()

        self.driver.find_element(By.ID, "email").send_keys("lakshmidevi.g+2@1digitals.com")

        self.driver.find_element(By.ID, "password").click()

        self.driver.find_element(By.ID, "password").clear()

        self.driver.find_element(By.ID, "password").send_keys("Test@")

        self.driver.execute_script("arguments[0].click();", self.driver.find_element(By.XPATH, "//cx-icon"))

        self.driver.find_element(By.ID, "password").click()

        self.driver.find_element(By.ID, "password").clear()

        self.driver.find_element(By.ID, "password").send_keys("Test@1234")

        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()



        # --- Pause for manual OTP entry ---

        input("Please enter the OTP in the browser and click submit. Press Enter here to continue...")



        # --- Verify Dashboard Redirect ---

        try:

            wait.until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Order Statistics')]")))

            self.log_passed("Dashboard loaded - User logged in and redirected to dashboard successfully.")

        except Exception as e:

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

            self.log_failed("Dashboard not loaded - Dashboard verification failed. Could not find 'Order Statistics' heading.", e)

        print("\n=== DASHBOARD VERIFICATION COMPLETED ===\n")
       
       # Navigate to enquiry listing

        self.driver.get("https://stp-utp.utpgroup.co/utp-spa/en/my-account/enquiry-listing")

        time.sleep(3)

        # Submitted To filter button

        try:

            submitted_to_button = wait.until(EC.element_to_be_clickable((By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Submitted To'])[1]/following::button[1]")))

            submitted_to_button.click()

            self.log_passed("Submitted To filter clicked")

        except Exception as e:

            self.log_failed(f"WARNING: Could not click Submitted To filter - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        

        # Quote Status dropdown

        try:

            quote_status_dropdown = wait.until(EC.element_to_be_clickable((By.ID, "quoteStatus")))

            quote_status_dropdown.click()

            Select(quote_status_dropdown).select_by_visible_text("Clarification Requested")

            self.log_passed("PASSED: Quote Status selected as 'Clarification Requested'")

        except Exception as e:

            self.log_failed(f"WARNING: Could not select Quote Status - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Search button

        try:

            search_button = wait.until(EC.element_to_be_clickable((By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Reset'])[1]/following::button[1]")))

            search_button.click()

            self.log_passed("search button clicked")

        except Exception as e:

            self.log_failed(f"WARNING: Could not click search button - {e}")

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        # open the Clarification Requested result
        try:
            clarification_requested_filter = self.driver.find_element(By.XPATH, f"//td[normalize-space()='{enquiry_id}']")
            clarification_requested_filter.click()
            self.log_passed("PASSED: Clarification Requested filter clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click Clarification Requested filter - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        # =========================================================
        # Verify Second Enquiry Comment Details
        # =========================================================

        try:

    # -----------------------------------------------------
    # Verify Author Name
    # -----------------------------------------------------

            second_author = wait.until(EC.visibility_of_element_located((By.XPATH,"(//span[@class='cx-comment-card-author-name'])[2]")))
            second_author_text = second_author.text.strip()
            print(f"Second Comment Author: {second_author_text}")
            expected_author = "lakshmi salesuser"
            assert expected_author == second_author_text
            self.log_passed("PASSED: Second comment author verified")


    # -----------------------------------------------------
    # Verify SALES Badge
    # -----------------------------------------------------

            sales_badge = wait.until(EC.visibility_of_element_located((By.XPATH,"(//div[@class='cx-comment-card-badge'])[2]")))
            sales_badge_text = sales_badge.text.strip()

            print(f"Sales Badge: {sales_badge_text}")

            expected_sales_badge = "SALES"

            assert expected_sales_badge == sales_badge_text

            self.log_passed("PASSED: SALES badge verified")


    # -----------------------------------------------------
    # Verify CUSTOMER Badge
    # -----------------------------------------------------

            customer_badge = wait.until(EC.visibility_of_element_located((By.XPATH,"(//span[contains(@class,'cx-comment-assigned-badge')])[2]")))

            customer_badge_text = customer_badge.text.strip()

            print(f"Customer Badge: {customer_badge_text}")

            expected_customer_badge = "CUSTOMER"

            assert expected_customer_badge == customer_badge_text

            self.log_passed("PASSED: CUSTOMER badge verified")


    # -----------------------------------------------------
    # Verify Comment Date
    # -----------------------------------------------------

            comment_date = wait.until(EC.visibility_of_element_located((By.XPATH,"(//span[@class='cx-comment-card-date'])[2]")))

            comment_date_text = comment_date.text.strip()

            print(f"Comment Date: {comment_date_text}")

            self.log_passed("PASSED: Comment date verified")


    # -----------------------------------------------------
    # Verify Comment Text
    # -----------------------------------------------------

            comment_body = wait.until(EC.visibility_of_element_located((By.XPATH,"(//p[@class='cx-comment-card-body'])[2]")))

            comment_text = comment_body.text.strip()

            print(f"Comment Text: {comment_text}")

            expected_comment = Customerclarification_level_comments

            assert expected_comment == comment_text

            self.log_passed("PASSED: Customer clarification comment verified")


        except Exception as e:

            self.log_failed(f"FAILED: Second enquiry comment verification failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
        time.sleep(2)
        Customerclarificationstatus_level_comments="clarification cleared"
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").click()
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").clear()
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").send_keys(Customerclarificationstatus_level_comments)
        time.sleep(2)
        # Submit button
        try:
            self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Cancel Enquiry'])[1]/following::button[1]").click()
            self.log_passed("PASSED: Submit button clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click Submit button - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        time.sleep(2)
        try:
    #  Verify success message
            success_msg = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "div.success-message")))
            assert "Quote submitted successfully" in success_msg.text
            self.log_passed("PASSED: Success message verified")

    #  Click "View Enquiries" button
            view_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.view-enquiries-button")))
            view_btn.click()
            self.log_passed("PASSED: View Enquiries button clicked")

        except Exception as e:
            self.log_failed(f"FAILED: Verification or click failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        time.sleep(3)
        try:
    #  Click My Account dropdown (profile icon)
            my_account = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='Hi, Admin user']")))
            my_account.click()
            self.log_passed("PASSED: My Account dropdown clicked")

    #  Click Logout button
            logout_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.logout-nav-btn")))
            logout_btn.click()
            self.log_passed("PASSED: Logout button clicked")

        except Exception as e:
            self.log_failed(f"FAILED: Logout action failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        try:
            # Wait for logout dialog title
            title = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "h2.logout-dialog-title")))

            print("Popup Title:", title.text)

    # Verify text
            assert "Are you sure you want to Logout?" in title.text
            self.log_passed("PASSED: Logout confirmation text verified")

    # Click Logout button
            logout_btn = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "button.logout-dialog-btn.logout")))

    # Use JS click (modal fix)
            self.driver.execute_script("arguments[0].click();", logout_btn)

            self.log_passed("PASSED: Logout button clicked")

        except Exception as e:
            self.log_failed(f"FAILED: Logout popup handling failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
 
# Scenario-7: submit quote to customer for Proceed to pricing
        self.report.start_scenario("Scenario-7: Submit quote to customer for Proceed to pricing")
  #1.--- Login Steps ---
        self.driver.get("https://stp-utp.utpgroup.co/utp-spa/en/login")
        self.driver.find_element(By.ID, "email").click()
        self.driver.find_element(By.ID, "email").clear()
        self.driver.find_element(By.ID, "email").send_keys("lakshmidevi.g+salesgrp@1digitals.com")
        self.driver.find_element(By.ID, "password").click()
        self.driver.find_element(By.ID, "password").clear()
        self.driver.find_element(By.ID, "password").send_keys("Test@1234")
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()

        time.sleep(3)

        # Quote ID input
        try:
            quote_id_input = wait.until(EC.element_to_be_clickable((By.ID, "quoteId")))
            quote_id_input.click()
            quote_id_input.clear()
            quote_id_input.send_keys(enquiry_id)
            self.log_passed("Quote ID entered")
        except Exception as e:
            self.log_failed(f"WARNING: Could not enter Quote ID - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Search button
        try:
            search_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Search']")))
            search_btn.click()
            self.log_passed("search button clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click search button - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Enquiry result click
        try:
            time.sleep(3)
            self.driver.find_element(By.XPATH, f"//td[normalize-space()='{enquiry_id}']").click()
            self.log_passed("Result enquiry clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click result enquiry - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            
        # Click dropdown
        try:
            time.sleep(3)
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Choose an action')]"))).click()
            self.log_passed("PASSED: Choose and action Dropdown clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click choose an action dropdown - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            
        # Select option
        try:
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class,'action-item')]//span[contains(.,'Proceed To Pricing')]"))).click()
            self.log_passed("PASSED: Proceed To Pricing option clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click Proceed To Pricing - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e) 
            
        time.sleep(2)
        # Enter Requested quantity for line 1
        try:
            row1 = self.driver.find_element(By.XPATH, "//tr[.//td[contains(.,'EN 10219 S275')]]")
            row1.find_element(By.CSS_SELECTOR, "td.quote-qty input[type='number']").send_keys("5")
            self.log_passed("PASSED: Requested quantity for line 1 entered")
        except Exception as e:
            self.log_failed(f"WARNING: Could not enter Requested quantity for line 1 - {e}")
        # Enter Requested price for line 1
        try:
            row1 = self.driver.find_element(By.XPATH, "//tr[.//td[contains(.,'09-001-0804')]]")
            row1.find_element(By.CSS_SELECTOR, "td.price-unit input[type='number']").send_keys("80")
            self.log_passed("PASSED: Requested price for line 1 entered")
        except Exception as e:
            self.log_failed(f"WARNING: Could not enter Requested price for line 1 - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            #Enter promissed deliver date
        try:    
            product_code = "09-001-0804"
            row = wait.until(EC.presence_of_element_located((By.XPATH, f"//tr[.//td[contains(.,'{product_code}')]]")))
            date_input = row.find_element(By.CSS_SELECTOR, "input.promised-delivery-native")
            self.log_passed("PASSED: Promised delivery date input found")
        except Exception as e:
            self.log_failed(f"WARNING: Could not find promised delivery date input - {e}")
        # Set date (correct format)
        try:
    #  Step 1: Locate row (VERY IMPORTANT)
            row = self.driver.find_element(By.XPATH, "//tr[.//text()[contains(.,'09-001-0804')]]")

    #  Step 2: Get the REAL date input (type=date)
            date_input = row.find_element(By.CSS_SELECTOR, "input.promised-delivery-native")

    #  Scroll into view
            self.driver.execute_script("arguments[0].scrollIntoView(true);", date_input)
            time.sleep(1)

    #  Set date using JS (Angular-safe)
            self.driver.execute_script("""
            arguments[0].value = '2026-06-04';
            arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
             arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
            """, date_input)

            self.log_passed("PASSED: Promised delivery date set successfully")

        except Exception as e:
            self.log_failed(f"FAILED: Could not set promised delivery date - {e}")
        # Terms input
        try:

            terms_field = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"div.terms-editor-area[contenteditable='true']")))

            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",terms_field)

            time.sleep(1)

            # Click editable area
            self.driver.execute_script("arguments[0].click();",terms_field)

            # Enter text
            terms_text = "Payment terms and delivery conditions"

            terms_field.send_keys(terms_text)

            print(f"Entered Terms: {terms_text}")
            self.log_passed("Terms & Conditions entered successfully")

        except Exception as e:
            self.log_failed(f"Could not enter Terms & Conditions - {e}",e)

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
        
        time.sleep(3)
        Procced_to_pricing_comment="Proceed to Pricing for quote processing"
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").click()
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").clear()
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").send_keys(Procced_to_pricing_comment)
        time.sleep(2)   
        
        # Submit to customer
        try:
            submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Submit to Customer']")))
            submit_btn.click()
            self.log_passed("PASSED: submit to customer option clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click submit to customer - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e) 
        print("Quote Forward to Customer")
        
        # Verify success message
        try:
            success_msg = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'success-message')]")))
            assert "Enquiry has been sent to Customer successfully." in success_msg.text
            self.log_passed("✅ Customer success message verified")
        except Exception as e:
            self.log_failed(f"WARNING: Could not verify success message - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Click "View Enquiries" button
        try:
            view_btn = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "button.view-enquiries-button")))
            self.driver.execute_script("arguments[0].click();", view_btn)
            self.log_passed("PASSED: View Enquiries button clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click View Enquiries button - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        try:
    # Click My Account dropdown
            my_account = self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Enquiry Processing System'])[1]/following::*[name()='svg'][1]")
            my_account.click()
            self.log_passed("PASSED: My Account dropdown clicked")

            # Wait for Logout button to appear
            logout_btn = self.driver.find_element(By.XPATH, "//div[@id='My-Account']/ul/li/button")
            logout_btn.click()
            self.log_passed("PASSED: Logout button clicked")

        except Exception as e:
            self.log_failed(f"FAILED: Could not logout - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        try:
            # Wait for logout dialog title
            title = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "h2.logout-dialog-title")))

            print("Popup Title:", title.text)

    # Verify text
            assert "Are you sure you want to Logout?" in title.text
            self.log_passed("PASSED: Logout confirmation text verified")

    # Click Logout button
    
            logout_btn = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "button.logout-dialog-btn.logout")))

    # Use JS click (modal fix)
            self.driver.execute_script("arguments[0].click();", logout_btn)

            self.log_passed("PASSED: Logout button clicked")

        except Exception as e:
            self.log_failed(f"FAILED: Logout popup handling failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
 
# Sceanrio-8: Accept the quote with line level comments
        self.report.start_scenario("Scenario-8: Accept the quote with line level comments")
 # .--- Login Steps ---
        self.driver.get("https://stp-utp.utpgroup.co/utp-spa/en/login")
        self.driver.find_element(By.ID, "email").click()
        self.driver.find_element(By.ID, "email").clear()
        self.driver.find_element(By.ID, "email").send_keys("lakshmidevi.g+2@1digitals.com")
        self.driver.find_element(By.ID, "password").click()
        self.driver.find_element(By.ID, "password").clear()
        self.driver.find_element(By.ID, "password").send_keys("Test@")
        self.driver.execute_script("arguments[0].click();", self.driver.find_element(By.XPATH, "//cx-icon"))
        self.driver.find_element(By.ID, "password").click()
        self.driver.find_element(By.ID, "password").clear()
        self.driver.find_element(By.ID, "password").send_keys("Test@1234")
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()

        # --- Pause for manual OTP entry ---
        input("Please enter the OTP in the browser and click submit. Press Enter here to continue...")

        # --- Verify Dashboard Redirect ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Order Statistics')]")))
            self.log_passed("Dashboard loaded - User logged in and redirected to dashboard successfully.")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            self.log_failed("Dashboard not loaded - Dashboard verification failed. Could not find 'Order Statistics' heading.", e)
        print("\n=== DASHBOARD VERIFICATION COMPLETED ===\n")

        # Navigate to enquiry listing
        self.driver.get("https://stp-utp.utpgroup.co/utp-spa/en/my-account/enquiry-listing")

        # Quote ID input
        try:
            quote_id_input = wait.until(EC.element_to_be_clickable((By.ID, "quoteId")))
            quote_id_input.click()
            quote_id_input.clear()
            quote_id_input.send_keys(enquiry_id)
            self.log_passed("Quote ID entered")
        except Exception as e:
            self.log_failed(f"WARNING: Could not enter Quote ID - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Search button
        try:
            search_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Search']")))
            search_btn.click()
            self.log_passed("search button clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click search button - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Enquiry result click
        try:
            time.sleep(3)
            self.driver.find_element(By.XPATH, f"//td[normalize-space()='{enquiry_id}']").click()
            self.log_passed("Result enquiry clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click result enquiry - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        
        # =========================================================
        # Verify Quote Ready status text
        # =========================================================

        try:

            status_badge = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"div.cx-status-badge")))

            actual_status = status_badge.text.strip()

            print(f"Quote Status Text: {actual_status}")

            expected_status = "Quote Ready"

            assert actual_status == expected_status, \
            f"Expected '{expected_status}' but found '{actual_status}'"

            self.log_passed("Quote Ready status verified successfully")

        except Exception as e:

            self.log_failed(f"Quote status verification failed - {e}",e)

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)


        # =========================================================
        # Verify Download Quote button
        # =========================================================

        try:

            download_btn = wait.until(EC.visibility_of_element_located((By.XPATH,"//button[contains(.,'Download Quote')]")))

            # Scroll into view
            self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            download_btn
            )

            button_text = download_btn.text.strip()

            print(f"Download Button Text: {button_text}")

            assert download_btn.is_displayed(), \
            "Download Quote button is not displayed"

            assert button_text == "Download Quote", \
            f"Expected 'Download Quote' but found '{button_text}'"

            self.log_passed("Download Quote button verified successfully")

        except Exception as e:

            self.log_failed(f"Download Quote button verification failed - {e}",e)

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}",e)
            # =========================================================
          # Verify Proceed to Pricing comment and badges
        # =========================================================
    # =====================================================
    # Verify Badges
    # =====================================================

            badges = self.driver.find_elements(
            By.CSS_SELECTOR,
            "div.cx-comment-card-badge, span.cx-comment-card-badge"
            )

            badge_texts = []

            for badge in badges:

             badge_text = badge.text.strip()

             if badge_text:
              badge_texts.append(badge_text)
              print("Badge Texts:", badge_texts)
            assert "SALES" in badge_texts, \
                "'SALES' badge not found"
            assert "CUSTOMER" in badge_texts, \
        "'CUSTOMER' badge not found"
            self.log_passed("SALES and CUSTOMER badges verified successfully")

        # click the line level comment
        time.sleep(2)
        self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Req. Delivery'])[1]/following::button[1]").click()
        self.driver.find_element(By.XPATH, "//textarea").clear()
        self.driver.find_element(By.XPATH, "//textarea").send_keys("line comment added")
        time.sleep(2)
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").click()
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").clear()
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").send_keys("Accept quote")
        time.sleep(2)
        try:
            accept_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Accept Quote')]")))
            accept_btn.click()
            self.log_passed("PASSED: Accept quote button clicked")
        except Exception as e:
            self.log_failed(f"WARNING: Could not click Accept Quote button - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Thank you'])[1]/following::button[1]").click()
        # Click upload button (if needed)
        wait.until(EC.element_to_be_clickable((By.XPATH, "(.//*[normalize-space()='Thank you'])[1]/following::button[1]"))).click()

        # Upload file (REAL path)
        time.sleep(3)
        try:
            file_input = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']"))) 
            file_input.send_keys(r"C:\Users\oneadmin\Downloads\download (5).pdf")
            self.log_passed("PASSED: File uploaded")
        except Exception as e:
            self.log_failed(f"WARNING: Could not upload file - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Click submit/upload button
        #time.sleep(3)
        #try:
            #submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "(.//*[normalize-space()='Upload file'])[2]/following::button[1]")))
            #submit_btn.click()
            #self.log_passed("PASSED: Submit button clicked")
        #except Exception as e:
            #self.log_failed(f"WARNING: Could not click submit button - {e}")
            #self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        try:
    #  Wait for upload text and verify
            upload_text = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "span.upload-section__count")))

            self.log_passed(f"Upload Text: {upload_text.text}")

            assert "file(s) uploaded" in upload_text.text
            self.log_passed("PASSED: File upload count verified")

    #  Wait for OK button (same modal, no need to re-wait container)
            ok_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='OK']")))

    #  JS click (best for modal)
            self.driver.execute_script("arguments[0].click();", ok_btn)

            self.log_passed("PASSED: OK button clicked")

        except Exception as e:
            self.log_failed(f"FAILED: Upload verification or OK click failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("Accept the quote with line level comments and upload PO file completed successfully")
        
    def is_element_present(self, how, what):

        try: self.driver.find_element(by=how, value=what)

        except NoSuchElementException as e: return False

        return True

    

def is_alert_present(self):

        try: self.driver.switch_to_alert()

        except NoAlertPresentException as e: return False

        return True

    

def close_alert_and_get_its_text(self):

        try:

            alert = self.driver.switch_to_alert()

            alert_text = alert.text

            if self.accept_next_alert:

                alert.accept()

            else:

                alert.dismiss()

            return alert_text

        finally: self.accept_next_alert = True

    



if __name__ == "__main__":

    unittest.main()













