# -*- coding: utf-8 -*-
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest, time

class PersonalDetailsVerification(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        options.add_experimental_option('excludeSwitches', ['enable-logging'])
        self.driver = webdriver.Chrome(options=options)
        self.driver.implicitly_wait(30)
        self.verificationErrors = []

    def tearDown(self):
        self.driver.quit()
        self.assertEqual([], self.verificationErrors)
    
    def test_personal_details_verification(self):
        driver = self.driver
        wait = WebDriverWait(driver, 10)
        
        # Navigate to your UTP application
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/login")
        
        # Login (you'll need to complete this manually or add your login steps)
        input("Please complete login manually and navigate to the page with 'Personal Details' link. Press Enter to continue...")
        
        # Click Personal Details
        try:
            driver.find_element(By.LINK_TEXT, "Personal Details").click()
            time.sleep(2)
            print("PASSED: Clicked Personal Details link successfully")
        except:
            print("FAILED: Could not click Personal Details link")
            return
        
        # --- Verify Personal Details ---
        print("\n=== VERIFYING PERSONAL DETAILS ===\n")
        
        # Verify UTP Sales Manager
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'UTP Sales Manager')]")))
            print("PASSED: UTP Sales Manager - Found successfully")
        except:
            print("FAILED: UTP Sales Manager - Not found")
        
        # Verify Phone Number +971 4 123 4567
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '+971 4 123 4567')]")))
            print("PASSED: Phone Number +971 4 123 4567 - Found successfully")
        except:
            print("FAILED: Phone Number +971 4 123 4567 - Not found")
        
        # Verify Email hassan.tariq@example.com
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'hassan.tariq@example.com')]")))
            print("PASSED: Email hassan.tariq@example.com - Found successfully")
        except:
            print("FAILED: Email hassan.tariq@example.com - Not found")
        
        # Verify Basic Details section
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Basic Details')]")))
            print("PASSED: Basic Details section - Found successfully")
        except:
            print("FAILED: Basic Details section - Not found")
        
        # Verify Manage Users
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Manage Users')]")))
            print("PASSED: Manage Users - Found successfully")
        except:
            print("FAILED: Manage Users - Not found")
        
        # Verify Finance user
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Finance user')]")))
            print("PASSED: Finance user - Found successfully")
        except:
            print("FAILED: Finance user - Not found")
        
        # Verify Phone Number +91 93456 42220
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '+91 93456 42220')]")))
            print("PASSED: Phone Number +91 93456 42220 - Found successfully")
        except:
            print("FAILED: Phone Number +91 93456 42220 - Not found")
        
        # Verify Email lakshmidevi.g+2@1digitals.com
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'lakshmidevi.g+2@1digitals.com')]")))
            print("PASSED: Email lakshmidevi.g+2@1digitals.com - Found successfully")
        except:
            print("FAILED: Email lakshmidevi.g+2@1digitals.com - Not found")
        
        # Verify CHANGE PASSWORD
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'CHANGE PASSWORD')]")))
            print("PASSED: CHANGE PASSWORD - Found successfully")
        except:
            print("FAILED: CHANGE PASSWORD - Not found")
        
        # Verify C_50200
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'C_50200')]")))
            print("PASSED: C_50200 - Found successfully")
        except:
            print("FAILED: C_50200 - Not found")
        
        print("\n=== PERSONAL DETAILS VERIFICATION COMPLETED ===\n")

if __name__ == "__main__":
    unittest.main()
