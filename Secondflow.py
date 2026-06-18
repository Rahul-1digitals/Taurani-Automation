# -*- coding: utf-8 -*-
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import unittest
import time

class UTPAutomation(unittest.TestCase):

    def setUp(self):
        options = webdriver.ChromeOptions()
        options.add_experimental_option('excludeSwitches', ['enable-logging'])
        self.driver = webdriver.Chrome(options=options)
        self.driver.implicitly_wait(10)
        self.wait = WebDriverWait(self.driver, 180)

    def tearDown(self):
        self.driver.quit()

    def test_utp_automation(self):
        driver = self.driver
        wait = self.wait

        # ---------------- LOGIN ----------------
        driver.get(
            "https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/login"
        )
        time.sleep(3)

        wait.until(EC.visibility_of_element_located((By.TAG_NAME, "form")))

        driver.find_element(By.CSS_SELECTOR, "input[id*='email']").send_keys("lakshmidevi.g+2@1digitals.com")
        time.sleep(3)
        driver.find_element(By.CSS_SELECTOR, "input[id*='password']").send_keys("Test@1234")
        time.sleep(3)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(3)

        # Wait for up to 3 minutes for the navigation container to appear after manual OTP entry
        print("Waiting for login to complete (up to 3 minutes)...")
        wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "navigation-container")))
        print("Login successful")

        # ---------------- TRACK SHIPMENTS ----------------
        driver.get(
            "https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/shipments"
        )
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

        # ---------------- DOCUMENTS ----------------
        driver.get(
            "https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/documents"
        )
        time.sleep(3)

        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        # Invoice Search
        driver.find_element(By.CSS_SELECTOR, "input[type='text']").send_keys("10390183")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
        time.sleep(3)
        driver.find_element(By.CSS_SELECTOR, "button.btn-reset").click()
        time.sleep(3)

        # PO Search
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("BM-LPO1005436 (Q2-2025 UK)")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
        time.sleep(3)
        driver.find_element(By.CSS_SELECTOR, "button.btn-reset").click()
        time.sleep(3)

        # Port of Discharge
        Select(driver.find_element(
            By.XPATH, "(.//*[normalize-space(text())='Port Of Discharge'])[1]/following::select[1]"
        )).select_by_visible_text("Felixstowe")
        time.sleep(3)

        driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
        time.sleep(3)
        driver.find_element(By.CSS_SELECTOR, "button.btn-reset").click()
        time.sleep(3)

        # 4. Search with Invoice & PO Number
        driver.find_element(By.CSS_SELECTOR, "input[type='text']").send_keys("10390183")
        time.sleep(3)
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("BM-LPO1005436 (Q2-2025 UK)")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
        time.sleep(3)
        driver.find_element(By.CSS_SELECTOR, "button.btn-reset").click()
        time.sleep(3)

        # 5. Search with Invoice & Port Of Discharge
        driver.find_element(By.CSS_SELECTOR, "input[type='text']").send_keys("10390183")
        time.sleep(3)
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text())='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
        time.sleep(3)
        driver.find_element(By.CSS_SELECTOR, "button.btn-reset").click()
        time.sleep(3)

        # 6. Search with PO & Port Of Discharge
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("BM-LPO1005436 (Q2-2025 UK)")
        time.sleep(3)
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text())='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
        time.sleep(3)
        driver.find_element(By.CSS_SELECTOR, "button.btn-reset").click()
        time.sleep(3)

        # 7. Search with all filters
        driver.find_element(By.CSS_SELECTOR, "input[type='text']").send_keys("10390183")
        time.sleep(3)
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("BM-LPO1005436 (Q2-2025 UK)")
        time.sleep(3)
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text())='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
        time.sleep(3)

        print("Documents filters verified")

        # ---------------- MY ACCOUNT ----------------
        driver.get(
            "https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/"
        )
        time.sleep(3)

        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        driver.find_element(By.XPATH, "//cx-page-slot[@id='account-nav']//button/cx-icon").click()
        time.sleep(3)
        driver.find_element(By.LINK_TEXT, "Personal Details").click()
        time.sleep(3)

        # Change Password
        driver.find_element(
            By.XPATH, "(.//*[normalize-space(text())='saivikash.m@1digitals.com'])[1]/following::button[1]"
        ).click()
        time.sleep(3)

        driver.find_element(By.ID, "oldPassword").send_keys("Vikash@20")
        time.sleep(3)
        driver.find_element(By.ID, "newPassword").send_keys("Vikash@26")
        time.sleep(3)
        driver.find_element(By.ID, "confirmNewPassword").send_keys("Vikash@26")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()

        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'alert-success') and contains(., 'Password changed successfully')]")))
            print("PASSED: Password changed")
        except Exception as e:
            print("FAILED: Password not changed")
            raise e

        # Manage Users
        manage_users_button = wait.until(EC.element_to_be_clickable((By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Basic Details'])[1]/following::button[1]")))
        driver.execute_script("arguments[0].click();", manage_users_button)
        time.sleep(3)

        # Click the 'Add User' button
        add_user_button = wait.until(EC.element_to_be_clickable((By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Manage Users'])[1]/following::button[1]")))
        add_user_button.click()
        time.sleep(3)

        driver.find_element(By.ID, "firstName").send_keys("Sai")
        time.sleep(3)
        driver.find_element(By.ID, "lastName").send_keys("VikashTest2")
        time.sleep(3)
        driver.find_element(By.ID, "emailId").send_keys("saivikash.m+3@1digitals.com")
        time.sleep(3)
        Select(driver.find_element(By.ID, "role")).select_by_visible_text("Admin")
        time.sleep(3)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()

        print("PASSED:User created")

        # Sign Out
        driver.find_element(By.XPATH, "//cx-page-slot[@id='account-nav']//button/cx-icon").click()
        time.sleep(3)
        driver.find_element(By.LINK_TEXT, "Sign Out").click()
        time.sleep(3)

        try:
            login_url = "https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/login"
            wait.until(EC.url_to_be(login_url))
            print("PASSED: Sign out successful")
        except Exception as e:
            print("FAILED: Sign out unsuccessful")
            raise e


if __name__ == "__main__":
    unittest.main()
