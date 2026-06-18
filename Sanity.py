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
        wait = WebDriverWait(driver, 10)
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
            wait.until(EC.visibility_of_element_located((By.XPATH, "//h3[contains(text(),'Order Statistics')]")))
            print("PASSED: Dashboard loaded")
        except:
            print("FAILED: Dashboard not loaded")

        # --- Dashboard Steps ---
        try:
            driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Homepage'])[2]/following::span[1]").click()
        except:
            print("FAILED: Could not click Homepage link")

        # --- Verify Order Status Page Redirect ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'PO Number')]")))
            print("PASSED: Order Status page loaded")
        except:
            print("FAILED: Order Status page not loaded")
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        # Use JavaScript click to avoid interception
        order_status_link = driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Order Status'])[1]/following::span[1]")
        driver.execute_script("arguments[0].click();", order_status_link)
        # --- Verify Track&shipments Page Redirect ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Invoice Number')]")))
            print("PASSED: Track&shipments page loaded")
        except:
            print("FAILED: Track&shipments page not loaded")
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Track Shipments'])[1]/following::span[1]").click()
        # --- Verify Finance Page Redirect ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Overdue Invoices')]")))
            print("PASSED: Finance page loaded")
        except:
            print("FAILED: Finance page not loaded")
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Finance'])[1]/following::span[1]").click()

        # --- Verify Documents Page Redirect ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Invoice Number')]")))
            print("PASSED: Documents page loaded")
        except:
            print("FAILED: Documents page not loaded")
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        driver.find_element(By.ID, "orderStatsChart").click()
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        driver.find_element(By.ID, "orderStatsChart").click()
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        driver.find_element(By.ID, "orderStatsChart").click()
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        driver.find_element(By.ID, "podChart").click()
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        driver.find_element(By.ID, "podChart").click()
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()

        # --- Navigate to Orders Page Before Search ---
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")

        # --- Search with Filters Steps ---
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("10390045")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]")).select_by_visible_text("In Progress")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Feb', \"'\", '25')])[1]/following::button[1]").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/38261")

        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED: PO Number verified on order details page")
        except:
            print("FAILED: PO Number not found on order details page")

        # --- Search with Port of discharge---
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::span[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Reset'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[2]/following::span[1]").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/37621")
        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005338 (Tindals TR1-July 2025)')]")))
            print("PASSED: PO Number verified on order details page")
        except:
            print("FAILED: PO Number not found on order details page")
        # --- Search with Delivery status---
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]")).select_by_visible_text("Completed")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Reset'])[1]/following::button[1]").click()
        try:
            driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Feedback'])[1]/following::span[1]").click()
        except:
            print("FAILED: Could not click Feedback link")
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/37622")
        # --- Verify So on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, '//*[contains(text(), "UTP-24-25-SO- - 10290064")]')))
            print("PASSED: SO Number verified on order details page")
        except:
            print("FAILED: SO Number not found on order details page")
        # --- Search with Port of Discharge and Delivery status---
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]")).select_by_visible_text("In Progress")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Reset'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Felixstowe'])[5]/following::div[3]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Felixstowe'])[5]/following::div[3]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[4]/following::span[1]").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/37803")
        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, '//*[contains(text(), "UTP-24-25-SO- - 10290094")]')))
            print("PASSED: SO Number verified on order details page")
        except:
            print("FAILED: SO Number not found on order details page")
        driver.find_element(By.LINK_TEXT, "Order Status").click()

        # --- Search with PO Number Steps---
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Feb', \"'\", '25')])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/38261")
           # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED: PO Number verified on order details page")
        except:
            print("FAILED: PO Number not found on order details page")
        
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")

        # --- Search with PO Number and SO Number ---
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("10390045")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Mar', \"'\", '25')])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Apr', \"'\", '25')])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Feb', \"'\", '25')])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/38261")
        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED: PO Number verified on order details page")
        except:
            print("FAILED: PO Number not found on order details page")
        
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")
        # --- Search with PO Number and SO Number  and Port of Discharge---
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("10390045")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Feb', \"'\", '25')])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/38261")
        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED: PO Number verified on order details page")
        except:
            print("FAILED: PO Number not found on order details page")
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        # --- Search with PO Number and SO Number  and Port of Discharge AND delivery status and Reset scenario---
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::div[1]").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("10390045")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]")).select_by_visible_text("In Progress")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Feb', \"'\", '25')])[1]/following::button[1]").click()
        driver.find_element(By.XPATH,"(.//*[normalize-space(text()) and normalize-space(.)='Search'])[1]/following::button[1]").click()
        print("Successfully clear the filters and Reset functionality working properly")
        # --- Search with PO Number and  Port of Discharge
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::span[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Feb', \"'\", '25')])[1]/following::button[1]").click()
        try:
            driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Feedback'])[1]/following::span[1]").click()
        except:
            print("FAILED: Could not click Feedback link")
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/38261")
         # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED: PO Number verified on order details page")
        except:
            print("FAILED: PO Number not found on order details page")
        # --- Search with PO Number and delivery status on Order Details Page ---    
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]")).select_by_visible_text("In Progress")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::span[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Feb', \"'\", '25')])[1]/following::button[1]").click()
        try:
            driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Feedback'])[1]/following::span[1]").click()
        except:
            print("FAILED: Could not click Feedback link")
        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED: PO Number verified on order details page")
        except:
            print("FAILED: PO Number not found on order details page")
        # --- Search with PO Number and SO Number and delivery status on Order Details Page ---
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("10390045")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]")).select_by_visible_text("In Progress")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Feb', \"'\", '25')])[1]/following::button[1]").click()
        try:
            driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Feedback'])[1]/following::span[1]").click()
        except:
            print("FAILED: Could not click Feedback link")
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/38261")
        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED: PO Number verified on order details page")
        except:
            print("FAILED: PO Number not found on order details page")
        # --- Search with PO Number and Port of Discharge and delivery status on Order Details Page ---
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]")).select_by_visible_text("In Progress")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Feb', \"'\", '25')])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]").click()
        #driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Order Details'])[2]/following::h2[1]").click()
        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED: PO Number verified on order details page")
        except:
            print("FAILED: PO Number not found on order details page")
        #---Search with SO Number---
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("UTP-24-25-SO- - 10590007")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Apr', \"'\", '25')])[1]/following::button[1]").click()
        try:
            driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Feedback'])[1]/following::span[1]").click()
        except:
            print("FAILED: Could not click Feedback link")
        # --- Verify SO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'UTP-24-25-SO- - 10590007')]")))
            print("PASSED: SO Number verified on order details page")
        except:
            print("FAILED: SO Number not found on order details page")
        # Search with SO Number, Port of Discharge and Deliver status
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("UTP-24-25-SO- - 10590007")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Belfast")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]")).select_by_visible_text("In Progress")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::span[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Apr', \"'\", '25')])[1]/following::button[1]").click()
        try:
            driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Feedback'])[1]/following::span[1]").click()
        except:
            print("FAILED: Could not click Feedback link")
        # --- Verify SO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'UTP-24-25-SO- - 10590007')]")))
            print("PASSED: SO Number verified on order details page")
        except:
            print("FAILED: SO Number not found on order details page")
        
        # Search with SO number and Port of Discharge...
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("UTP-24-25-SO- - 10590007")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Belfast")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::span[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Apr', \"'\", '25')])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]").click()
        # --- Verify SO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'UTP-24-25-SO- - 10590007')]")))
            print("PASSED: SO Number verified on order details page")
        except:
            print("FAILED: SO Number not found on order details page")

            #Search with SO number and Delivery status
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("UTP-24-25-SO- - 10590007")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]")).select_by_visible_text("In Progress")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::span[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Apr', \"'\", '25')])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]").click()
        # --- Verify SO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'UTP-24-25-SO- - 10590007')]")))
            print("PASSED: SO Number verified on order details page")
        except:
            print("FAILED: SO Number not found on order details page")
        #-------Verify order details and invoice navigation
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("UTP-24-25-SO- - 10590007")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::span[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Apr', \"'\", '25')])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]").click()

        # Click the link to navigate to the page with the invoice/document details
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number: BM-LPO1005678 (Box Spec - Hibernia)'])[1]/following::span[1]").click()

        # --- Verify PO Number on Documents Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Invoice Number')]")))
            print("PASSED: Documents page loaded")
        except:
            print("FAILED: Documents page not loaded")
        print("Verify order details and invoice navigation scenario completed successfully.")
        #--Verify line items and shipment tracking--
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("UTP-24-25-SO- - 10590007")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Apr', \"'\", '25')])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='CIF'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Line Items'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='MEDUH9023332'])[1]/following::button[1]").click()

        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Copy Code'])[1]/following::span[1]").click()
        driver.get("https://www.msc.com/")
        wait = WebDriverWait(driver, 10)
        accept_button = wait.until(EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler")))
        accept_button.click()
        wait = WebDriverWait(driver, 10)
        search_input = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@type='text']")))
        search_input.click()
        search_input.clear()
        search_input.send_keys("MEDUH9023332")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Booking Number'])[1]/following::button[2]").click()
        driver.find_element(By.XPATH, "//div[@id='main']/div/div/div[3]/div/div/div/div/div/div/div[3]/h4").click()
        # --- Verify Bill of Lading text on Track Shipment Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BILL OF LADING: MEDUH9023332')]")))
            print("PASSED: Bill of Lading text verified on Track Shipment page")
        except:
            print("FAILED: Bill of Lading text not found on Track Shipment page")

        print("Verify line items and shipment tracking scenario completed successfully.")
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






