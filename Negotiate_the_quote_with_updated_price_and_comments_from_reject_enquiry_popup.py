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

        # Quote ID input
        try:
            quote_id_input = wait.until(EC.element_to_be_clickable((By.ID, "quoteId")))
            quote_id_input.click()
            quote_id_input.clear()
            quote_id_input.send_keys("00041088")
            print("PASSED: Quote ID entered")
        except Exception as e:
            print(f"WARNING: Could not enter Quote ID - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Search button
        try:
            search_button = wait.until(EC.element_to_be_clickable((By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Reset'])[1]/following::button[1]")))
            search_button.click()
            print("PASSED: search button clicked")
        except Exception as e:
            print(f"WARNING: Could not click search button - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Charleston result click
        try:
            time.sleep(3)
            self.driver.find_element(By.XPATH, "//td[normalize-space()='00041088']").click()
            print("PASSED: Charleston result clicked")
        except Exception as e:
            print(f"WARNING: Could not click Charleston result - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # click the line level comment
        time.sleep(2)
        self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Req. Delivery'])[1]/following::button[1]").click()
        self.driver.find_element(By.XPATH, "//textarea").clear()
        self.driver.find_element(By.XPATH, "//textarea").send_keys("line comment added")
        time.sleep(2)
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").click()
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").clear()
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").send_keys("Negotiate quote")
        time.sleep(2)
        #Reject quote
        try:
            reject_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Reject Quote')]")))
            reject_btn.click()
            print("PASSED: Reject quote button clicked")
        except Exception as e:
            print(f"WARNING: Could not click Reject quote button - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        # Negotiate button in negotiate pop up
        try:
            negotiate_btn = wait.until(EC.presence_of_element_located((By.XPATH, "//button[contains(@class,'btn btn-outline')and contains(.,'Negotiate')]")))
            negotiate_btn.click()
            print("PASSED: Yes,Reject quote button clicked")  
        except Excepttion as e:
            print(f"WARNING: Could not click Yes,Reject quote button - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Enter Requested quantity for line 1
        try:
            row1 = driver.find_element(By.XPATH, "//tr[.//text()[contains(.,'ASTM A53')]]")
            row1.find_element(By.CSS_SELECTOR, "input.negotiate-input").send_keys("5")
            print("PASSED: Requested quantity for line 1 entered")
        except Exception as e:
            print(f"WARNING: Could not enter Requested quantity for line 1 - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Enter Requested quantity for line 2
        try:
            row2 = driver.find_element(By.XPATH, "//tr[.//text()[contains(.,'N 10219 S235')]]")
            row2.find_element(By.CSS_SELECTOR, "input.negotiate-input").send_keys("10")
            print("PASSED: Requested quantity for line 2 entered")
        except Exception as e:
            print(f"WARNING: Could not enter Requested quantity for line 2 - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Enter Requested price for line 1
        try:
            row1 = driver.find_element(By.XPATH, "//tr[.//text()[contains(.,'09-001-0529')]]")
            row1.find_element(By.CSS_SELECTOR, "input.request-price-number").send_keys("80")
            print("PASSED: Requested price for line 1 entered")
        except Exception as e:
            print(f"WARNING: Could not enter Requested price for line 1 - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        
        # Enter Requested price for line 2
        try:
            row2 = driver.find_element(By.XPATH, "//tr[.//text()[contains(.,'09-001-0605')]]")
            row2.find_element(By.CSS_SELECTOR, "input.request-price-number").send_keys("90")
            print("PASSED: Requested price for line 2 entered")
        except Exception as e:
            print(f"WARNING: Could not enter Requested price for line 2 - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        #Negotiation Remarks
        try:
            remarks_box = wait.until(EC.element_to_be_clickable((By.XPATH, "//textarea[contains(@placeholder,'negotiation')]")))
            remarks_box.click()
            remarks_box.send_keys("Negotiating for better price and delivery timeline.")
            print("PASSED: Negotiation remarks entered")
        except Exception as e:
            print(f"WARNING: Could not enter Negotiation remarks - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        #Submit button
        try:
            submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Submit')]")))
            submit_btn.click()
            print("PASSED: Submit button clicked")
        except Exception as e:
            print(f"WARNING: Could not click Submit button - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        # Verify success message
        try:
            success_msg = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'success-message')]")))
            assert "Negotiation submitted successfully" in success_msg.text
            print("✅ Success message verified")
        except Exception as e:
            print(f"WARNING: Could not verify success message - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Click "View Enquiries" button
        try:
            view_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='View Enquiries']")))
            view_btn.click()
            print("PASSED: View Enquiries button clicked")
        except Exception as e:
            print(f"WARNING: Could not click View Enquiries button - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        print("Negotiate the cannot fullfill quote with updated price and quantity and comments")

    def is_element_present(self, how, what):
        try: 
            self.driver.find_element(by=how, value=what)
        except NoSuchElementException as e: 
            return False
        return True

    def is_alert_present(self):
        try: 
            self.driver.switch_to_alert()
        except NoAlertPresentException as e: 
            return False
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
        finally: 
            self.accept_next_alert = True


if __name__ == "__main__":
    unittest.main()
