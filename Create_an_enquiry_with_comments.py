# -*- coding: utf-8 -*-
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import NoAlertPresentException
import unittest, time, re, os
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AppDynamicsJob(unittest.TestCase):
    def setUp(self):
        # AppDynamics will automatically override this web driver
        # as documented in https://docs.appdynamics.com/display/PRO44/Write+Your+First+Script
        self.driver = webdriver.Firefox()
        self.driver.implicitly_wait(30)
        self.base_url = "https://www.google.com/"
        self.verificationErrors = []
        self.accept_next_alert = True
    
    def take_screenshot(self, name, exception=None):
        """Take screenshot with timestamp and exception info"""
        try:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            exception_info = ""
            if exception:
                exception_info = f"_{str(exception).replace(' ', '_').replace('/', '_')[:50]}"
            filename = f"screenshots/{name}_{timestamp}{exception_info}.png"
            
            # Create screenshots directory if it doesn't exist
            os.makedirs("screenshots", exist_ok=True)
            
            self.driver.save_screenshot(filename)
            print(f"Screenshot saved: {filename}")
        except Exception as e:
            print(f"Could not save screenshot: {e}")
    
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

        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Homepage'])[2]/following::span[1]").click()
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Logout'])[1]/following::button[1]").click()
        driver.find_element_by_xpath("//input").click()
        driver.find_element_by_xpath("//input").clear()
        driver.find_element_by_xpath("//input").send_keys("09-001-0605")
        driver.find_element_by_xpath("//input").send_keys(Keys.ENTER)
        driver.find_element_by_xpath("//div[@id='product-results-list']/custom-product-list-item/div/div[2]/div/div[2]/custom-add-to-cart/form/button/span").click()
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Get a custom quote tailored to your requirements.'])[1]/following::div[4]").click()
        driver.find_element_by_xpath("//label/div/button/cx-icon").click()
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Get a custom quote tailored to your requirements.'])[1]/following::div[4]").click()
        driver.find_element_by_id("uom-select").click()
        Select(driver.find_element_by_id("uom-select")).select_by_visible_text("Meter")
        driver.find_element_by_xpath("//div[@id='product-results-list']/custom-product-list-item/div/div[2]/div/div[2]/custom-add-to-cart/form/button/span").click()
        driver.find_element_by_id("uom-select").click()
        Select(driver.find_element_by_id("uom-select")).select_by_visible_text("Pound")
        driver.find_element_by_xpath("//div[@id='product-results-list']/custom-product-list-item[2]/div/div[2]/div/div[2]/custom-add-to-cart/form/button/span").click()
        driver.find_element_by_id("uom-select").click()
        Select(driver.find_element_by_id("uom-select")).select_by_visible_text("Piece")
        driver.find_element_by_xpath("//input[@type='number']").click()
        driver.find_element_by_xpath("//input[@type='number']").clear()
        driver.find_element_by_xpath("//input[@type='number']").send_keys("17")
        driver.find_element_by_xpath("//div[@id='product-results-list']/custom-product-list-item[4]/div/div[2]/div/div[2]/custom-add-to-cart/form/button/span").click()
        driver.find_element_by_id("uom-select").click()
        Select(driver.find_element_by_id("uom-select")).select_by_visible_text("Foot")
        driver.find_element_by_xpath("//input[@type='number']").click()
        driver.find_element_by_xpath("//input[@type='number']").clear()
        driver.find_element_by_xpath("//input[@type='number']").send_keys("12")
        driver.find_element_by_xpath("//div[@id='product-results-list']/custom-product-list-item[5]/div/div[2]/div/div[2]/custom-add-to-cart/form/button/span").click()
        driver.find_element_by_id("uom-select").click()
        Select(driver.find_element_by_id("uom-select")).select_by_visible_text("US TON (short ton)")
        driver.find_element_by_xpath("//input[@type='number']").click()
        driver.find_element_by_xpath("//input[@type='number']").clear()
        driver.find_element_by_xpath("//input[@type='number']").send_keys("16")
        driver.find_element_by_xpath("//div[@id='product-results-list']/custom-product-list-item[6]/div/div[2]/div/div[2]/custom-add-to-cart/form/button/span").click()
        driver.find_element_by_id("uom-select").click()
        Select(driver.find_element_by_id("uom-select")).select_by_visible_text("UK TON (long ton)")
        driver.find_element_by_xpath("//div[@id='product-results-list']/custom-product-list-item[7]/div/div[2]/div/div[2]/custom-add-to-cart/form/div/div/custom-item-counter/button[2]").click()
        driver.find_element_by_xpath("//div[@id='product-results-list']/custom-product-list-item[7]/div/div[2]/div/div[2]/custom-add-to-cart/form/div/div/custom-item-counter/button[2]").click()
        driver.find_element_by_xpath("//div[@id='product-results-list']/custom-product-list-item[7]/div/div[2]/div/div[2]/custom-add-to-cart/form/div/div/custom-item-counter/button[2]").click()
        driver.find_element_by_xpath("//div[@id='product-results-list']/custom-product-list-item[7]/div/div[2]/div/div[2]/custom-add-to-cart/form/button/span").click()
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Get a custom quote tailored to your requirements.'])[1]/following::button[1]").click()
        driver.find_element_by_xpath("//input[@type='checkbox']").click()
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Select All (7/7)'])[1]/following::select[1]").click()
        Select(driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Select All (7/7)'])[1]/following::select[1]")).select_by_visible_text("Al Ain")
        driver.find_element_by_xpath("//input[@type='text']").click()
        driver.find_element_by_xpath("//input[@type='date']").clear()
        driver.find_element_by_xpath("//input[@type='date']").send_keys("2026-04-30")
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Select All (7/7)'])[1]/following::button[1]").click()
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Al Ain'])[2]/following::select[1]").click()
        driver.find_element_by_xpath("//textarea").click()
        driver.find_element_by_xpath("//textarea").clear()
        driver.find_element_by_xpath("//textarea").send_keys("09-001-3971")
        driver.find_element_by_xpath("//div[3]/textarea").click()
        driver.find_element_by_xpath("//div[3]/textarea").clear()
        driver.find_element_by_xpath("//div[3]/textarea").send_keys("AI ain")
        driver.find_element_by_xpath("//div[7]/div[2]/div/input").click()
        driver.find_element_by_xpath("//div[7]/div[2]/div/input").clear()
        driver.find_element_by_xpath("//div[7]/div[2]/div/input").send_keys("478")
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='EN 10219 S235 JRH MS Pipe 114.30X03.00X06.130MTR'])[1]/following::select[1]").click()
        Select(driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='EN 10219 S235 JRH MS Pipe 114.30X03.00X06.130MTR'])[1]/following::select[1]")).select_by_visible_text("PCS")
        driver.find_element_by_xpath("//div[6]/div[2]/div/input").click()
        driver.find_element_by_xpath("//div[6]/div[2]/div/input").clear()
        driver.find_element_by_xpath("//div[6]/div[2]/div/input").send_keys("1667")
        driver.find_element_by_xpath("//div[3]/textarea").click()
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='|'])[1]/following::button[1]").click()
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Cancel'])[1]/following::button[1]").click()
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Your enquiry has been submitted successfully!'])[1]/following::button[1]").click()
    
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
