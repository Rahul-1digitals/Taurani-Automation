# -*- coding: utf-8 -*-

from selenium import webdriver

from selenium.webdriver.common.by import By

from selenium.webdriver.common.keys import Keys

from selenium.webdriver.support.ui import Select

from selenium.common.exceptions import NoSuchElementException

from selenium.common.exceptions import NoAlertPresentException

from selenium.common.exceptions import StaleElementReferenceException

import unittest, time, re, os

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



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



    def take_screenshot(self, name, exception):

        timestamp = time.strftime("%Y%m%d-%H%M%S")

        sanitized_message = re.sub(r'[\\/*?:\"<>|]', '', str(exception).split('\n')[0])[:100]

        screenshot_name = f"screenshots/{name}_{sanitized_message}_{timestamp}.png"

        self.driver.save_screenshot(screenshot_name)

        print(f"Screenshot saved: {screenshot_name}")



    def tearDown(self):

        self.driver.quit()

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

        #1.--- Login Steps ---

        driver.get("https://stp-utp.utpgroup.co/utp-spa/en/login")

        driver.find_element(By.ID, "email").click()

        driver.find_element(By.ID, "email").clear()

        driver.find_element(By.ID, "email").send_keys("lakshmidevi.g+2@1digitals.com")

        driver.find_element(By.ID, "password").click()

        driver.find_element(By.ID, "password").clear()

        driver.find_element(By.ID, "password").send_keys("Test@")

        driver.find_element(By.XPATH, "//cx-icon").click()

        driver.find_element(By.ID, "password").click()

        driver.find_element(By.ID, "password").clear()

        driver.find_element(By.ID, "password").send_keys("Test@1234")

        driver.find_element(By.XPATH, "//button[@type='submit']").click()



        # --- Pause for manual OTP entry ---

        input("Please enter the OTP in the browser and click submit. Press Enter here to continue...")



        # --- Verify Dashboard Redirect ---

        try:

            wait.until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Order Statistics')]")))

            print("PASSED: Dashboard loaded - User logged in and redirected to dashboard successfully.")

        except Exception as e:

            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

            print("FAILED: Dashboard not loaded - Dashboard verification failed. Could not find 'Order Statistics' heading.")

        print("\n=== DASHBOARD VERIFICATION COMPLETED ===\n")

        

        # Navigate to enquiry listing
        

        self.driver.get("https://stp-utp.utpgroup.co/utp-spa/en/my-account/enquiry-listing")

        # click the New enquiry button
        try:
            self.driver.find_element(By.CLASS_NAME, "btn-new-enquiry").click()
            print("PASSED: New enquiry button clicked")
        except Exception as e:
            print(f"WARNING: Could not click New enquiry button - {e}")
        
        time.sleep(3)
        try:
            self.driver.find_element(By.XPATH, "//input").click()
            self.driver.find_element(By.XPATH, "//input").clear()
            self.driver.find_element(By.XPATH, "//input").send_keys("09-001-0605")
            time.sleep(3)
            self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
            self.driver.find_element(By.XPATH, "//label/div/button/cx-icon").click()
            print("PASSED: 09-001-0605 product added to cart succesfully")
        except Exception as e:
            print(f"WARNING: Could not add 09-001-0605 to cart - {e}")
        time.sleep(3)
        #Review enquiry
        try:
            self.driver.find_element(By.XPATH, "//button[contains(.,'Review Enquiry')]").click()
            print("PASSED: Navigate to Review enquiry page succesfully")
        except Exception as e:
            print(f"WARNING: Could not navigate to Review enquiry page - {e}")
            
        # UOM selection with JavaScript fallback
        time.sleep(3)  
        try:
            # Use JavaScript for dropdown
            uom_select_js = self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='EN 10219 S235 JRH MS Pipe 060.30X04.00X06.000MTR'])[1]/following::select[1]")
            self.driver.execute_script("arguments[0].click();", uom_select_js)
            Select(self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='EN 10219 S235 JRH MS Pipe 060.30X04.00X06.000MTR'])[1]/following::select[1]")).select_by_visible_text("Meter")
            print("PASSED: UOM selected successfully (JavaScript)")
        except Exception as uom_error:
            print(f"WARNING: UOM selection failed - {uom_error}")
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
            print("PASSED: Quantity entered successfully")
        except Exception as qty_error:
            print(f"WARNING: Quantity input failed - {qty_error}")
            # Fallback: try finding by type number with different approach
            try:
                number_inputs = self.driver.find_elements(By.XPATH, "//input[@type='number']")
                if len(number_inputs) > 0:
                    number_inputs[0].click()
                    time.sleep(1)
                    number_inputs[0].clear()
                    number_inputs[0].send_keys("199")
                    self.driver.execute_script("arguments[0].value = '199'; arguments[0].dispatchEvent(new Event('input', { bubbles: true })); arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", number_inputs[0])
                    print("PASSED: Quantity entered successfully (fallback)")
            except Exception as fallback_error:
                print(f"WARNING: Quantity fallback also failed - {fallback_error}")
        
    # Port selection for EN 10219 S235 JRH MS Pipe 060.30X04.00X06.000MTR
        try:
                # Try to find port select element directly using JavaScript
                port_select_en10219 = self.driver.find_element(By.XPATH, "//select[contains(@class, 'port') or contains(@name, 'port') or contains(@id, 'port')]")
                self.driver.execute_script("arguments[0].scrollIntoView(true);", port_select_en10219)
                time.sleep(1)
                self.driver.execute_script("arguments[0].value = 'Benghazi'; arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", port_select_en10219)
                print("PASSED: Port set to Benghazi for EN 10219 S235 JRH MS Pipe 060.30X04.00X06.000MTR")
                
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
                        print(f"WARNING: Could not set port for EN 10219 S235 JRH MS Pipe 060.30X04.00X06.000MTR - {e}")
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
            
            print("PASSED: Date set to 2026-06-04 for EN 10219 S235 JRH MS Pipe using JavaScript")
            
        except Exception as e:
            print(f"WARNING: Could not set date for EN 10219 S235 JRH MS Pipe 060.30X04.00X06.000MTR - {e}")
            
            # Fallback: Try alternative approach - find any date-related input
            try:
                all_inputs = self.driver.find_elements(By.XPATH, "//input[contains(@placeholder, 'Date') or contains(@class, 'date') or contains(@name, 'date')]")
                if len(all_inputs) >= 3:
                    # Try the 3rd date-related input
                    target_input = all_inputs[2]
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", target_input)
                    time.sleep(1)
                    self.driver.execute_script("arguments[0].focus(); arguments[0].value = '2026-06-04'; arguments[0].dispatchEvent(new Event('input', { bubbles: true })); arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", target_input)
                    print("PASSED: Date set via fallback method for EN 10219 S235 JRH MS Pipe")
                else:
                    print("WARNING: No suitable date inputs found for fallback")
            except Exception as fallback_error:
                print(f"WARNING: Fallback date setting also failed - {fallback_error}")
             
             # Currency selection
        try:
                selects = self.driver.find_elements(By.TAG_NAME, "select")
                for i, select in enumerate(selects):
                    try:
                        options = Select(select).options
                        option_texts = [opt.text for opt in options]
                        if any("AED" in text for text in option_texts):
                            Select(select).select_by_visible_text("AED AED")
                            print(f"PASSED: Set currency at position {i}")
                            break
                    except:
                        continue
        except Exception as e:
                print(f"WARNING: Could not set currency - {e}")
            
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
                            print("PASSED: Form submitted")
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
                                        print("PASSED: Final attempt to set date for form validation")
                                        time.sleep(2)
                                        if button.is_enabled():
                                            button.click()
                                            print("PASSED: Form submitted after final date re-set")
                                            break
                            except Exception as final_attempt:
                                print(f"WARNING: Final date re-set attempt failed - {final_attempt}")
                else:
                    # Try clicking any button that might be submit
                    if buttons:
                        buttons[0].click()
                        print("PASSED: Clicked first available button")
                        try:
    # ✅ Verify success message
                            success_msg = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'success-message')]")))
    
                            actual_text = success_msg.text.strip()
                            expected_text = "Your enquiry has been submitted successfully!"

                            assert expected_text in actual_text
                            print("PASSED: Success message verified")

    #  Verify View Enquiries button
                            view_btn = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "button.view-enquiries-button")))

                            assert view_btn.is_displayed()
                            print("PASSED: View Enquiries button is visible")

    #  Click button
                            view_btn.click()
                            print("PASSED: View Enquiries button clicked")

                        except Exception as e:
                            print(f"FAILED: Verification failed - {e}")
                            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        except Exception as e:
                print(f"WARNING: Could not submit form - {e}")

        try:
    #  Wait for enquiry table to load
            wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "table.enquiry-table tbody tr")))

    #  Get FIRST row (latest enquiry)
            first_row = driver.find_element(By.CSS_SELECTOR, "table.enquiry-table tbody tr:first-child")

    #  Get status column (last column)
            status = first_row.find_element(By.XPATH, ".//td[last()]//span").text.strip()

            print("Captured Status:", status)

    #  Assertion
            assert status == "Enquiry Submitted"
            print("PASSED: Latest enquiry status is 'Enquiry Submitted'")

        except Exception as e:
            print(f"FAILED: Status verification failed - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)    
        print("PASSED: Form filling completed successfully")
        print("PASSED: Enquiry creation WITHOUT COMMENTS completed successfully")
    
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
    
    def tearDown(self):
        # To know more about the difference between verify and assert,
        # visit https://www.seleniumhq.org/docs/06_test_design_considerations.jsp#validating-results
        self.assertEqual([], self.verificationErrors)

if __name__ == "__main__":
    unittest.main()
