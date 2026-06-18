# -*- coding: utf-8 -*-
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import NoAlertPresentException
import unittest, time, re, requests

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
    
    def test_app_dynamics_job(self):
        driver = self.driver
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

        # --- Fetch OTP from API ---
        api_url = "https://api.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/occ/v2/utp-spa/users/current/verificationToken?lang=en&curr=USD"
        
        # NOTE: This Bearer token might expire. You may need to update it if the script fails.
        headers = {
            'Authorization': 'Bearer dSY7BdVI0C1jikRmGCrCPyUAv-M',
            'Content-Type': 'application/json',
            'Accept': 'application/json',
        }

        payload = {
            "purpose": "LOGIN",
            "loginId": "lakshmidevi.g@1digitals.com",
            "password": "Test@1234"
        }

        try:
            response = requests.post(api_url, headers=headers, json=payload)
            response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
            
            # Assuming the OTP is in a field named 'token'. You may need to adjust this.
            otp = response.json().get('token')
            if not otp or len(otp) != 6:
                self.fail(f"Failed to get a valid OTP from the API. Response: {response.text}")

            # --- Enter the fetched OTP ---
            for i, digit in enumerate(otp):
                driver.find_element(By.ID, f"otp-input-{i}").send_keys(digit)
            
            driver.find_element(By.XPATH, "//button[@type='submit']").click()

        except requests.exceptions.RequestException as e:
            self.fail(f"API call to fetch OTP failed: {e}")
    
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
