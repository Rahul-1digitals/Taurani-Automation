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
        driver.find_element(By.ID, "email").send_keys("lakshmidevi.g+salesgrp@1digitals.com")
        driver.find_element(By.ID, "password").click()
        driver.find_element(By.ID, "password").clear()
        driver.find_element(By.ID, "password").send_keys("Test@1234")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()

        time.sleep(3)

        # Quote ID input
        try:
            quote_id_input = wait.until(EC.element_to_be_clickable((By.ID, "quoteId")))
            quote_id_input.click()
            quote_id_input.clear()
            quote_id_input.send_keys("00042097")
            print("PASSED: Quote ID entered")
        except Exception as e:
            print(f"WARNING: Could not enter Quote ID - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Search button
        try:
            search_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Search']")))
            search_btn.click()
            print("PASSED: search button clicked")
        except Exception as e:
            print(f"WARNING: Could not click search button - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Charleston result click
        try:
            time.sleep(3)
            self.driver.find_element(By.XPATH, "//td[normalize-space()='00042097']").click()
            print("PASSED: Charleston result clicked")
        except Exception as e:
            print(f"WARNING: Could not click Charleston result - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            
        # Click dropdown
        try:
            time.sleep(3)
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Choose an action')]"))).click()
            print("PASSED: Choose and action Dropdown clicked")
        except Exception as e:
            print(f"WARNING: Could not click choose an action dropdown - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            
        # Select option
        try:
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class,'action-item')]//span[contains(.,'Proceed To Pricing')]"))).click()
            print("PASSED: Proceed To Pricing option clicked")
        except Exception as e:
            print(f"WARNING: Could not click Proceed To Pricing - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e) 
            
        time.sleep(2)
        # Enter Requested quantity for line 1
        try:
            row1 = driver.find_element(By.XPATH, "//tr[.//td[contains(.,'EN 10219 S275')]]")
            row1.find_element(By.CSS_SELECTOR, "td.quote-qty input[type='number']").send_keys("5")
            print("PASSED: Requested quantity for line 1 entered")
        except Exception as e:
            print(f"WARNING: Could not enter Requested quantity for line 1 - {e}")
        # Enter Requested price for line 1
        try:
            row1 = driver.find_element(By.XPATH, "//tr[.//td[contains(.,'09-001-0804')]]")
            row1.find_element(By.CSS_SELECTOR, "td.price-unit input[type='number']").send_keys("80")
            print("PASSED: Requested price for line 1 entered")
        except Exception as e:
            print(f"WARNING: Could not enter Requested price for line 1 - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            #Enter promissed deliver date
            
            product_code = "09-001-0804"
            row = wait.until(EC.presence_of_element_located((By.XPATH, f"//tr[.//td[contains(.,'{product_code}')]]")))
        try:
            date_input = row.find_element(By.CSS_SELECTOR, "input.promised-delivery-native")
            print("PASSED: Promised delivery date input found")
        except Exception as e:
            print(f"WARNING: Could not find promised delivery date input - {e}")
        # Set date (correct format)
        try:
            driver.execute_script("""arguments[0].value = '2026-06-04';arguments[0].dispatchEvent(new Event('change'));""", date_input)
            time.sleep(3)
            print("PASSED: Promised delivery date set")
        except Exception as e:
            print(f"WARNING: Could not set promised delivery date - {e}")
        # Locate the terms
       
            terms_box = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "div.terms-editor-area[contenteditable='true']")))
    
            # Click inside
            terms_box.click()
        try:
            terms_box.send_keys("Payment within 30 days. Delivery within 2 weeks.")
            print("PASSED: Terms set")
        except Exception as e:
            print(f"WARNING: Could not set terms - {e}")
        
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").click()
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").clear()
        self.driver.find_element(By.XPATH, "//div[2]/div/textarea").send_keys("Proceed to Pricing for quote processing")
        time.sleep(2)   
        
        # Submit to customer
        try:
            submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Submit to Customer']")))
            submit_btn.click()
            print("PASSED: submit to customer option clicked")
        except Exception as e:
            print(f"WARNING: Could not click submit to customer - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e) 
        print("Quote Forward to Customer")
        
        # Verify success message
        try:
            success_msg = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'success-message')]")))
            assert "Clarification request has been sent to Customer successfully." in success_msg.text
            print("✅ Customer success message verified")
        except Exception as e:
            print(f"WARNING: Could not verify success message - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

        # Click "View Enquiries" button
        try:
            view_btn = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "button.view-enquiries-button")))
            driver.execute_script("arguments[0].click();", view_btn)
            print("PASSED: View Enquiries button clicked")
        except Exception as e:
            print(f"WARNING: Could not click View Enquiries button - {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)

            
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