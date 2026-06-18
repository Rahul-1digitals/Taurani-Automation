# -*- coding: utf-8 -*-
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import NoAlertPresentException
import unittest, time, re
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

    def tearDown(self):
        self.driver.quit()
        self.assertEqual([], self.verificationErrors)
    
    def test_app_dynamics_job(self):
        driver = self.driver
        # --- Login Steps ---
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/login")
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
            wait = WebDriverWait(driver, 10)
            order_stats_heading = wait.until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(), 'Order Statistics')]")))
            expected_heading = "Order Statistics"
            self.assertEqual(order_stats_heading.text, expected_heading)
            print("User logged in and redirected to dashboard successfully.")
        except Exception as e:
            self.fail(f"Dashboard verification failed. Could not find 'Order Statistics' heading. Error: {e}")
        
        #--Search with Invoice Number--
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Order Status'])[1]/following::span[1]").click()
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("10690081")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::button[1]").click()

        # --- Verify Invoice Number on Details Page ---
        try:
            wait = WebDriverWait(driver, 10)
            invoice_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '10690081')]")))
            self.assertTrue(invoice_element.is_displayed())
            print("Successfully verified the Invoice Number on the details page.")
        except Exception as e:
            self.fail(f"Invoice Number verification failed on details page. Error: {e}")

        #---Search with PO Number---
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Search'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "//div[3]/input").click()
        driver.find_element(By.XPATH, "//div[3]/input").clear()
        driver.find_element(By.XPATH, "//div[3]/input").send_keys("BM-LPO1005678 (Box Spec - Hibernia)")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::button[1]").click()

        # --- Verify Invoice Numbers on Details Page ---
        invoice_numbers_to_verify = ["10690104", "10690184", "107190037"]
        for invoice_number in invoice_numbers_to_verify:
            try:
                wait = WebDriverWait(driver, 10)
                invoice_element = wait.until(EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{invoice_number}')]")))
                self.assertTrue(invoice_element.is_displayed())
                print(f"Successfully verified the Invoice Number {invoice_number} on the details page.")
            except Exception as e:
                self.fail(f"Invoice Number {invoice_number} verification failed on details page. Error: {e}")
        #---Search with BL Number---
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Search'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("MEDUH9027598")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::button[1]").click()

        # --- Verify Invoice Number and Shipping Provider on Details Page ---
        try:
            wait = WebDriverWait(driver, 10)
            # Verify Invoice Number
            invoice_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '10690184')]")))
            self.assertTrue(invoice_element.is_displayed())
            print("Successfully verified the Invoice Number 10690184 on the details page and Search with BL Number is successful")
            
            # Verify Shipping Provider
            shipping_provider_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'MSC')]")))
            self.assertTrue(shipping_provider_element.is_displayed())
            print("Successfully verified the Shipping Provider MSC on the details page and Search with BL Number is successful.")
            
        except Exception as e:
            self.fail(f"Verification failed on details page. Error: {e}")
        #--Search with Invoice number and PO Number--
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Search'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("107190263")
        driver.find_element(By.XPATH, "//div[3]/input").click()
        driver.find_element(By.XPATH, "//div[3]/input").clear()
        driver.find_element(By.XPATH, "//div[3]/input").send_keys("BM-LPO1005606 (Tindal TR1 Sep Shipment)")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::button[1]").click()
        try:
            wait = WebDriverWait(driver, 10)
            # Verify Invoice Number
            invoice_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '107190263')]")))
            self.assertTrue(invoice_element.is_displayed())
            print("Successfully verified the Invoice Number 107190263 on the details page and Search with Invoice number and PO Number is successful")
            
            # Verify Shipping Provider
            shipping_provider_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'MSC')]")))
            self.assertTrue(shipping_provider_element.is_displayed())
            print("Successfully verified the Shipping Provider MSC on the details page and Search with Invoice number and PO Number is successful.")
            
        except Exception as e:
            self.fail(f"Verification failed on details page. Error: {e}")
        #--Search with Invoice number and BL Number--
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Search'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("107190263")
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("MEDUH9069244")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::button[1]").click()
        try:
            wait = WebDriverWait(driver, 10)
            # Verify Invoice Number
            invoice_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '107190263')]")))
            self.assertTrue(invoice_element.is_displayed())
            print("Successfully verified the Invoice Number 107190263 on the details page AND Search with Invoice number and BL Number is successful")
            
            # Verify Shipping Provider
            shipping_provider_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'MSC')]")))
            self.assertTrue(shipping_provider_element.is_displayed())
            print("Successfully verified the Shipping Provider MSC on the details page AND Search with Invoice number and BL Number is successful.")
        except Exception as e:
            self.fail(f"Search with Invoice number and BL Number failed. Error: {e}")
        #--Search with BL number and PO Number--
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Search'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("MEDUH9069244")
        driver.find_element(By.XPATH, "//div[3]/input").click()
        driver.find_element(By.XPATH, "//div[3]/input").clear()
        driver.find_element(By.XPATH, "//div[3]/input").send_keys("BM-LPO1005606 (Tindal TR1 Sep Shipment)")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::button[1]").click()
        try:
            wait = WebDriverWait(driver, 10)
            # Verify Invoice Number
            invoice_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '107190263')]")))
            self.assertTrue(invoice_element.is_displayed())
            print("Successfully verified the Invoice Number 107190263 on the details page AND Search with PO number and BL Number is successful")
            
            # Verify Shipping Provider
            shipping_provider_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'MSC')]")))
            self.assertTrue(shipping_provider_element.is_displayed())
            print("Successfully verified the Shipping Provider MSC on the details page AND Search with PO number and BL Number is successful.")
        except Exception as e:
            self.fail(f"Search with Invoice number and BL Number failed. Error: {e}")
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/shipments")
        time.sleep(3)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
 
        # 1. Search with Invoice Number
        driver.find_element(By.CSS_SELECTOR, "input[type='text']").send_keys("10690081")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
        time.sleep(3)
 
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'10690081')]")))
            print("PASSED: Search with Invoice Number")
        except Exception as e:
            print("FAILED: Search with Invoice Number")
            raise e
 
        driver.find_element(By.XPATH, "//button[normalize-space()='Reset']").click()
        time.sleep(3)
 
        # 2. Search with PO Number
        driver.find_element(By.XPATH, "//div[3]/input").send_keys("BM-LPO1005678 (Box Spec - Hibernia)")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
        time.sleep(3)
 
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'10690104')]")))
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'10690184')]")))
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'107190037')]")))
            print("PASSED: Search with PO Number")
        except Exception as e:
            print("FAILED: Search with PO Number")
            raise e
 
        driver.find_element(By.XPATH, "//button[normalize-space()='Reset']").click()
        time.sleep(3)
 
        # 3. Search with BL Number
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("DXB0990763")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
        time.sleep(3)
 
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'DXB0990763')]")))
            print("PASSED: Search with BL Number")
        except Exception as e:
            print("FAILED: Search with BL Number")
            raise e
 
        driver.find_element(By.XPATH, "//button[normalize-space()='Reset']").click()
        time.sleep(3)
 
        # 4. Invoice + PO
        driver.find_element(By.CSS_SELECTOR, "input[type='text']").send_keys("10690184")
        time.sleep(3)
        driver.find_element(By.XPATH, "//div[3]/input").send_keys("BM-LPO1005678 (Box Spec - Hibernia)")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
        time.sleep(3)
 
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'10690184')]")))
            print("PASSED: Invoice + PO search")
        except Exception as e:
            print("FAILED: Invoice + PO search")
            raise e
 
        driver.find_element(By.XPATH, "//button[normalize-space()='Reset']").click()
        time.sleep(3)
 
        # 5. Search with Invoice & BL Number
        driver.find_element(By.CSS_SELECTOR, "input[type='text']").send_keys("10690081")
        time.sleep(3)
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("EBKG13167401")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
        time.sleep(3)
 
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'10690081')]")))
            print("PASSED: Search with Invoice & BL Number")
        except Exception as e:
            print("FAILED: Search with Invoice & BL Number")
            raise e
 
        driver.find_element(By.XPATH, "//button[normalize-space()='Reset']").click()
        time.sleep(3)
 
        # 6. Search with PO & BL Number
        driver.find_element(By.XPATH, "//div[3]/input").send_keys("BM-LPO1005678 (Box Spec - Hibernia)")
        time.sleep(3)
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("MEDUH9027598")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
        time.sleep(3)
 
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'10690184')]")))
            print("PASSED: Search with PO & BL Number")
        except Exception as e:
            print("FAILED: Search with PO & BL Number")
            raise e
 
        driver.find_element(By.XPATH, "//button[normalize-space()='Reset']").click()
        time.sleep(3)
 
        # 7. Search with all filters
        driver.find_element(By.CSS_SELECTOR, "input[type='text']").send_keys("10690184")
        time.sleep(3)
        driver.find_element(By.XPATH, "//div[3]/input").send_keys("BM-LPO1005678 (Box Spec - Hibernia)")
        time.sleep(3)
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("MEDUH9027598")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
        time.sleep(5)
 
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'10690184')]")))
            print("PASSED: All Search Filters")
        except Exception as e:
            print("FAILED: All Search Filters")
            raise e
    def is_element_present(self, how, what):
        try: self.driver.find_element(how, what)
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