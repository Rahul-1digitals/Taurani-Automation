# -*- coding: utf-8 -*-
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import NoAlertPresentException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest, time, re, os

class AppDynamicsJob(unittest.TestCase):
    def setUp(self):
        # AppDynamics will automatically override this web driver
        # as documented in https://docs.appdynamics.com/display/PRO44/Write+Your+First+Script
        options = webdriver.ChromeOptions()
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
    
    def test_app_dynamics_job(self):
        driver = self.driver
        #--Verify the account deactivation message with valid(Inactive user) credentials--
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/login")
        driver.find_element(By.ID, "email").click()
        driver.find_element(By.ID, "email").clear()
        driver.find_element(By.ID, "email").send_keys("lakshmidevi.g@1digitals.com")
        driver.find_element(By.ID, "password").click()
        driver.find_element(By.ID, "password").clear()
        driver.find_element(By.ID, "password").send_keys("Test@")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()

        try:
            wait = WebDriverWait(driver, 10)
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Your account has been deactivated. Please contact your administrator or UTP support.')]")))
            print("PASSED: Verified account deactivation message.")
        except Exception as e:
            print(f"FAILED: Could not verify account deactivation message. Error: {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        #--Verify the failed to generate OTP message with Invalid credentials--
        driver.find_element(By.ID, "email").click()
        driver.find_element(By.ID, "email").clear()
        driver.find_element(By.ID, "email").send_keys("lakshmidevi.g+2@1digitals.com")
        driver.find_element(By.ID, "password").click()
        driver.find_element(By.ID, "password").clear()
        driver.find_element(By.ID, "password").send_keys("Test@")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        try:
            wait = WebDriverWait(driver, 10)
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Failed to generate OTP. Please try again later.')]")))
            print("PASSED: Failed to generate OTP. Please try again later message coming")
        except Exception as e:
            print(f"FAILED: Failed to generate OTP. Please try again later. Error: {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        #--Verify the forgot password link with valid credentials--
        try:
            wait = WebDriverWait(driver, 10)
            forgot_password_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@class, 'btn-link') and contains(text(), 'Forgot Password?')]")))
            forgot_password_link.click()
        except Exception as e:
            print(f"FAILED: Could not click 'Forgot Password?' link. Error: {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            time.sleep(5)
        try:
            wait = WebDriverWait(driver, 10)
            email_field = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@id='email' and @formcontrolname='userEmail']")))
            email_field.click()
            email_field.clear()
            email_field.send_keys("lakshmidevi.g+2@1digitals.com")
        except Exception as e:
            print(f"FAILED: Could not interact with the email field. Error: {e}")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        try:
            wait = WebDriverWait(driver, 10)
            wait.until(EC.url_contains("login/forgot-password/success"))
            print("PASSED: Successfully submitted the forgot password request.")
        except Exception as e:
            print(f"FAILED: An email has been sent to you with information on how to reset your password. Error: {e}")
            print("--- Page Source at Time of Failure ---")
            print(driver.page_source)
            print("--- End Page Source ---")
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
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
        self.driver.quit()
        self.assertEqual([], self.verificationErrors)

if __name__ == "__main__":
    unittest.main()
