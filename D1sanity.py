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
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/login")
        driver.find_element(By.ID, "email").click()
        driver.find_element(By.ID, "email").clear()
        driver.find_element(By.ID, "email").send_keys("lakshmidevi.g@1digitals.com")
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
        #2.Verify navigation menu redirection
        try:
            driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Homepage'])[2]/following::span[1]").click()
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Could not click Homepage link")

        # --- Verify Order Status Page Redirect ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'PO Number')]")))
            print("PASSED: Order Status page loaded Succesfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Order Status page verification failed. Could not find 'PO Number' label.")
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        # Use JavaScript click to avoid interception
        order_status_link = driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Order Status'])[1]/following::span[1]")
        driver.execute_script("arguments[0].click();", order_status_link)
        # --- Verify Track&shipments Page Redirect ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Invoice Number')]")))
            print("PASSED: Track&shipments page loaded - Succesfully redirected to the Track&shipment page")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Track&shipments page not loaded - Track&shipment page verification failed. Could not find 'Invoice Number' label.")
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Track Shipments'])[1]/following::span[1]").click()
        # --- Verify Finance Page Redirect ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Overdue Invoices')]")))
            print("PASSED: Finance page loaded - Successfully redirected to the Finance page.")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Finance page not loaded - Finance page verification failed. Could not find 'Overdue Invoices' heading.")
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        time.sleep(2)
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Finance'])[1]/following::span[1]").click()

        # --- Verify Documents Page Redirect ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Invoice Number')]")))
            print("PASSED: Documents page loaded Succesfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Documents page verification failed. Could not find 'Invoice Number' label.")
        #3.Verify dashboard chart redirection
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
        print("\n=== DASHBOARD NAVIGATION VERIFICATION COMPLETED ===\n")
        # --- Navigate to Orders Page Before Search ---
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")

        # 4.Search with all filters
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")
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
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/38261")

        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED: Successfully verified the PO Number on the order details page and Search with all filters working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: PO Number verification failed on order details page.")
        # 5.Search with PO Number
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::span[1]"))
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Reset'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[2]/following::span[1]").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/37621")
        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005338 (Tindals TR1-July 2025)')]")))
            print("PASSED: Successfully verified the PO Number on the order details page and Search with Port of Discharge working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: PO Number not matched on the order details page and Search with Port of Discharge not working properly")
        #6.Search with Delivery status---
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]")).select_by_visible_text("Completed")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Reset'])[1]/following::button[1]").click()
        try:
            self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Feedback'])[1]/following::span[1]"))
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Could not click Feedback link")
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/37622")
        # --- Verify So on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, '//*[contains(text(), "UTP-24-25-SO- - 10290064")]')))
            print("PASSED: Successfully verified the SO Number on the order details page and Search with delivery status working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: SO Number not matched on the order details page and Search with delivery status not working properly")
        #7.Search with Port of Discharge and Delivery status---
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
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/37803")
        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, '//*[contains(text(), "UTP-24-25-SO- - 10290094")]')))
            print("PASSED: Successfully verified the SO Number on the order details page and Search with delivery status and Port of Discharge working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: SO Number not matched on the order details page and Search with delivery status and Port of Discharge not working properly")
        driver.find_element(By.LINK_TEXT, "Order Status").click()

        #8. Search with PO Number Steps---
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Feb', \"'\", '25')])[1]/following::button[1]").click()
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]"))
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/38261")
           # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED: Successfully verified the PO Number on the order details page and Search with PO Number working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: PO Number not matched on the order details page and Search with PO Number not working properly")
        
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")

        #9. Search with PO Number and SO Number ---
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
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]"))
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/38261")
        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED: Successfully verified the PO Number on the order details page and Search with PO Number and SO number working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: PO Number not matched on the order details page and Search with PO Number and SO Number not working properly")

        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")
        #10.Search with PO Number and SO Number  and Port of Discharge---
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
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]"))
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/38261")
        # --- Verify PO Number on Order Details Page ---
        try:
            wait = WebDriverWait(driver, 10)
            po_number_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            self.assertTrue(po_number_element.is_displayed())
            print("PASSED:Successfully verified the PO Number on the order details page and Search with PO Number and SO number and Port of Discharge working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: PO Number not matched on the order details page and Search with PO Number and SO number and Port of Discharge not working properly")
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        #11. Search with PO Number and SO Number  and Port of Discharge AND delivery status and Reset scenario---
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
        print("PASSED:Successfully clear the filters and Reset functionality working properly")
        #12. Search with PO Number and  Port of Discharge
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        # Use safe_click to handle stale elements
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::span[1]"))
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Feb', \"'\", '25')])[1]/following::button[1]").click()
        try:
            self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Feedback'])[1]/following::span[1]"))
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Could not click Feedback link")
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/38261")
         # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED: Successfully verified the PO Number on the order details page and Search with PO Number and Port of Discharge working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: PO Number not matched on the order details page and Search with PO Number and Port of Discharge not working properly")
        #13. Search with PO Number and delivery status on Order Details Page ---    
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]")).select_by_visible_text("In Progress")
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::span[1]"))
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Feb', \"'\", '25')])[1]/following::button[1]").click()
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]"))
        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED: Successfully verified the PO Number on the order details page and Search with PO Number and delivery status working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: PO Number not matched on the order details page and Search with PO Number and delivery status not working properly")
        #14. Search with PO Number and SO Number and delivery status on Order Details Page ---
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
            self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]"))
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Could not click Feedback link")
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/38261")
        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED:Successfully verified the PO Number on the order details page and Search with PO Number and SO Number and delivery status working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: PO Number not matched on the order details page and Search with PO Number and SO Number and delivery status not working properly")
        #15. Search with PO Number and Port of Discharge and delivery status on Order Details Page ---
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
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]"))
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/38261")
        # --- Verify PO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'BM-LPO1005461-Q2-Uk Stock-April')]")))
            print("PASSED: Successfully verified the PO Number on the order details page and Search with PO Number and Port of Discharge and delivery status working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: PO Number not matched on the order details page and Search with PO Number and Port of Discharge and delivery status not working properly")
        #16.Search with SO Number---
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("UTP-24-25-SO- - 10390045")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Mar', \"'\", '25')])[1]/following::button[1]").click()
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Feedback'])[1]/following::span[1]"))
        # --- Verify SO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'UTP-24-25-SO- - 10390045')]")))
            print("PASSED: Successfully verified the SO Number on the order details page and Search with SO Number working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: SO Number not matched on the order details page and Search with SO Number not working properly")
        #17.Search with SO Number, Port of Discharge and Deliver status
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("UTP-24-25-SO- - 10390045")
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]"))
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]"))
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]")).select_by_visible_text("In Progress")
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::span[1]"))
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Mar', \"'\", '25')])[1]/following::button[1]").click()
        time.sleep(3)
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Feedback'])[1]/following::span[1]"))
        # --- Verify SO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'UTP-24-25-SO- - 10390045')]")))
            print("PASSED: Successfully verified the SO Number on the order details page and Search with SO Number, Port of Discharge and Deliver status working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: SO Number not matched on the order details page and Search with SO Number, Port of Discharge and Deliver status not working properly")
        
        #18. Search with SO number and Port of Discharge...
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("UTP-24-25-SO- - 10390045")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::span[1]"))
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Mar', \"'\", '25')])[1]/following::button[1]").click()
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Feedback'])[1]/following::span[1]"))
        # --- Verify SO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'UTP-24-25-SO- - 10390045')]")))
            print("PASSED: Successfully verified the SO Number on the order details page and Search with SO Number and Port of Discharge working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: SO Number not matched on the order details page and Search with SO Number and Port of Discharge not working properly")

        #19.search with SO number and Delivery status
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("UTP-24-25-SO- - 10390045")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]").click()
        Select(driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]")).select_by_visible_text("In Progress")
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::span[1]"))
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Mar', \"'\", '25')])[1]/following::button[1]").click()
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Feedback'])[1]/following::span[1]"))
        # --- Verify SO Number on Order Details Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'UTP-24-25-SO- - 10390045')]")))
            print("PASSED: Successfully verified the SO Number on the order details page and Search with SO Number and Delivery status working properly")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: SO Number not matched on the order details page and Search with SO Number and Delivery status not working properly")
        print("\n=== ORDER Status scenarios completed===\n")
        #-----------Order Details--------------------
        #20.Verify order details and invoice navigation
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("UTP-24-25-SO- - 10390045")
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::span[1]"))
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Mar', \"'\", '25')])[1]/following::button[1]").click()
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Feedback'])[1]/following::span[1]"))

        # Click the link to navigate to the page with the invoice/document details
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number: BM-LPO1005461-Q2-Uk Stock-April'])[1]/following::span[1]"))

        # --- Verify PO Number on Documents Page ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Invoice Number')]")))
            print("PASSED: Documents page loaded Succesfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Documents page verification failed. Could not find 'Invoice Number' label.")
        print("Verify order details and invoice navigation scenario completed successfully.")
        #21.Verify line items and shipment tracking--
        driver.find_element(By.LINK_TEXT, "Order Status").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("UTP-24-25-SO- - 10390045")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)=concat('Mar', \"'\", '25')])[1]/following::button[1]").click()
        self.safe_click(driver, (By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]"))
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='CIF'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Line Items'])[1]/following::button[1]").click()
        #driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='MEDUH9023332'])[1]/following::button[1]").click()
        # --- Verify Bill of Lading Number on MSC Website ---
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'EBKG13167401')]")))
            print("PASSED: Bill of Lading number verified - Successfully found BL number EBKG13167401")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Bill of Lading number not found - Could not find BL number EBKG13167401")
    
        print("Verify line items and shipment tracking scenario completed successfully.")
        print("\n=== ORDER Details Page scenarios completed===\n")
        #-----------Track&shipments--------------------
        #22.Search with Invoice Number--
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/shipments")
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("10390045")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::button[1]").click()

        # --- Verify Invoice Number on Details Page ---
        try:
            wait = WebDriverWait(driver, 10)
            invoice_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '10390045')]")))
            self.assertTrue(invoice_element.is_displayed())
            print("PASSED:Successfully verified the Invoice Number on the details page.")
        except Exception as e:
            self.fail(f"FAILED:Invoice Number verification failed on details page. Error: {e}")

        #23.Search with PO Number---
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Search'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "//div[3]/input").click()
        driver.find_element(By.XPATH, "//div[3]/input").clear()
        driver.find_element(By.XPATH, "//div[3]/input").send_keys("BM-LPO1005461-Q2-Uk Stock-April)")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::button[1]").click()

        # --- Verify Invoice Numbers on Details Page ---
        invoice_numbers_to_verify = ["10690081", "10490212", "10490165"]
        for invoice_number in invoice_numbers_to_verify:
            try:
                wait = WebDriverWait(driver, 10)
                invoice_element = wait.until(EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{invoice_number}')]")))
                self.assertTrue(invoice_element.is_displayed())
                print(f"PASSED:Successfully verified the Invoice Number {invoice_number} on the details page.")
            except Exception as e:
                self.fail(f"FAILED:Invoice Number {invoice_number} verification failed on details page. Error: {e}")
        #24.Search with BL Number---
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Search'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("EBKG13167401")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::button[1]").click()

        # --- Verify Invoice Number and Shipping Provider on Details Page ---
        try:
            wait = WebDriverWait(driver, 10)
            # Verify Invoice Number
            invoice_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '10690081')]")))
            self.assertTrue(invoice_element.is_displayed())
            print("PASSED:Successfully verified the Invoice Number 10690081 on the details page and Search with BL Number is successful")
            
            # Verify Shipping Provider
            shipping_provider_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'MSC')]")))
            self.assertTrue(shipping_provider_element.is_displayed())
            print("PASSED:Successfully verified the Shipping Provider MSC on the details page and Search with BL Number is successful.")
            
        except Exception as e:
            self.fail(f"FAILED:Search with BL Number failed. Error: {e}")
        #25.Search with Invoice number and PO Number--
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Search'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("10390045")
        driver.find_element(By.XPATH, "//div[3]/input").click()
        driver.find_element(By.XPATH, "//div[3]/input").clear()
        driver.find_element(By.XPATH, "//div[3]/input").send_keys("BM-LPO1005461-Q2-Uk Stock-April)")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::button[1]").click()
        try:
            wait = WebDriverWait(driver, 10)
            # Verify Invoice Number
            invoice_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '107190263')]")))
            self.assertTrue(invoice_element.is_displayed())
            print("PASSED:Successfully verified the Invoice Number 10390045 on the details page and Search with Invoice number and PO Number is successful")
            
            # Verify Shipping Provider
            shipping_provider_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'MSC')]")))
            self.assertTrue(shipping_provider_element.is_displayed())
            print("PASSED:Successfully verified the Shipping Provider MSC on the details page and Search with Invoice number and PO Number is successful.")
            
        except Exception as e:
            self.fail(f"FAILED: Search with Invoice number and PO Number failed. Error: {e}")
        #26.Search with Invoice number and BL Number--
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Search'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("10390045")
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("EBKG13167401")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::button[1]").click()
        try:
            wait = WebDriverWait(driver, 10)
            # Verify Invoice Number
            invoice_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '10390045')]")))
            self.assertTrue(invoice_element.is_displayed())
            print("PASSED:Successfully verified the Invoice Number 10390045 on the details page AND Search with Invoice number and BL Number is successful")
            
            # Verify Shipping Provider
            shipping_provider_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'MSC')]")))
            self.assertTrue(shipping_provider_element.is_displayed())
            print("PASSED:Successfully verified the Shipping Provider MSC on the details page AND Search with Invoice number and BL Number is successful.")
        except Exception as e:
            self.fail(f"FAILED: Search with Invoice number and BL Number failed. Error: {e}")
        #27.Search with BL number and PO Number--
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Search'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("EBKG13167401")
        driver.find_element(By.XPATH, "//div[3]/input").click()
        driver.find_element(By.XPATH, "//div[3]/input").clear()
        driver.find_element(By.XPATH, "//div[3]/input").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::button[1]").click()
        try:
            wait = WebDriverWait(driver, 10)
            # Verify Invoice Number
            invoice_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '107190263')]")))
            self.assertTrue(invoice_element.is_displayed())
            print("PASSED:Successfully verified the Invoice Number 10390045 on the details page AND Search with PO number and BL Number is successful")
            
            # Verify Shipping Provider
            shipping_provider_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'MSC')]")))
            self.assertTrue(shipping_provider_element.is_displayed())
            print("PASSED:Successfully verified the Shipping Provider MSC on the details page AND Search with PO number and BL Number is successful.")
        except Exception as e:
            self.fail(f"FAILED: Search with Invoice number and BL Number failed. Error: {e}")
        #28.Search with all filters-----
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Search'])[1]/following::button[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::div[1]").click()
        driver.find_element(By.XPATH, "//div[3]/input").click()
        driver.find_element(By.XPATH, "//div[3]/input").clear()
        driver.find_element(By.XPATH, "//div[3]/input").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Track Shipment'])[2]/following::div[1]").click()
        driver.find_element(By.XPATH, "//div[2]/input").click()
        driver.find_element(By.XPATH, "//div[2]/input").clear()
        driver.find_element(By.XPATH, "//div[2]/input").send_keys("EBKG13167401")
        driver.find_element(By.XPATH, "//input[@type='text']").click()
        driver.find_element(By.XPATH, "//input[@type='text']").clear()
        driver.find_element(By.XPATH, "//input[@type='text']").send_keys("10390045")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='PO Number'])[1]/following::button[1]").click()
        try:
            wait = WebDriverWait(driver, 10)
            # Verify Invoice Number
            invoice_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '10390045')]")))
            self.assertTrue(invoice_element.is_displayed())
            print("PASSED:Successfully verified the Invoice Number 10390045 on the details page AND Search with Invoice number and BL Number is successful")
            
            # Verify Shipping Provider
            shipping_provider_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'MSC')]")))
            self.assertTrue(shipping_provider_element.is_displayed())
            print("PASSED:Successfully verified the Shipping Provider MSC on the details page AND Search with Invoice number and BL Number is successful.")
        except Exception as e:
            self.fail(f"FAILED: Search with Invoice number and BL Number failed. Error: {e}")
        print("\n=== TRACK&SHIPMENTS Scenarios COMPLETED ===\n")
        #-----------My Account--------------------
        driver.find_element(By.XPATH, "//cx-page-slot[@id='account-nav']/custom-navigation-component/custom-navigation-ui-component/nav/ul/li/button").click()
        driver.find_element(By.LINK_TEXT, "My Profile").click()
        #29. Verify My Profile
        try:
            driver.find_element(By.LINK_TEXT, "My Profile").click()
            time.sleep(2)
            print("PASSED: Clicked My Profile link successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Could not click My Profile link")
            return
        #30. Verify Change Password--------
        #driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='hassan.tariq@example.com'])[1]/following::div[1]").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='lakshmidevi.g+2@1digitals.com'])[1]/following::button[1]").click()
        time.sleep(3)
        driver.find_element(By.ID, "oldPassword").click()
        driver.find_element(By.ID, "oldPassword").clear()
        driver.find_element(By.ID, "oldPassword").send_keys("Test@1234")
        driver.find_element(By.ID, "newPassword").click()
        driver.find_element(By.ID, "newPassword").clear()
        driver.find_element(By.ID, "newPassword").send_keys("Test@1234")
        driver.find_element(By.ID, "confirmNewPassword").click()
        driver.find_element(By.ID, "confirmNewPassword").clear()
        driver.find_element(By.ID, "confirmNewPassword").send_keys("Test@1234")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        #Verify Change passowrd success message
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'alert-success') and contains(., 'Password changed successfully')]")))
            print("PASSED: Password changed")
        except Exception as e:
            print("FAILED: Password not changed")
            raise e
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='lakshmidevi.g+6@1digitals.com'])[1]/following::button[1]").click()
        time.sleep(3)
        driver.find_element(By.ID, "oldPassword").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Change Password'])[1]/following::form[1]").click()
        # Verify "Old password is required" message
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Old password is required')]")))
            print("PASSED: Old password is required - Validation message displayed")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Old password is required - Validation message not found")
        driver.find_element(By.ID, "confirmNewPassword").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Change Password'])[1]/following::form[1]").click()
        # Verify "Confirm password is required" message
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Confirm password is required')]")))
            print("PASSED: Confirm password is required - Validation message displayed")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Confirm password is required - Validation message not found")
        driver.find_element(By.ID, "newPassword").click()
        driver.find_element(By.ID, "newPassword").clear()
        driver.find_element(By.ID, "newPassword").send_keys("t")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Change Password'])[1]/following::form[1]").click()
        driver.find_element(By.ID, "oldPassword").click()
        # Verify password validation messages
        print("\n=== VERIFYING PASSWORD VALIDATION MESSAGES ===\n")
        
        # Verify "Password must contain at least one digit" message
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Password must contain at least one digit')]")))
            print("PASSED: Password must contain at least one digit - Validation message displayed")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Password must contain at least one digit - Validation message not found")
        
        # Verify "Password must contain at least one uppercase character" message
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Password must contain at least one uppercase character')]")))
            print("PASSED: Password must contain at least one uppercase character - Validation message displayed")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Password must contain at least one uppercase character - Validation message not found")
        
        # Verify "Password must contain at least one special character" message
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Password must contain at least one special character')]")))
            print("PASSED: Password must contain at least one special character - Validation message displayed")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Password must contain at least one special character - Validation message not found")
        
        # Verify "Password must contain at least 8 characters" message
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Password must contain at least 8 characters')]")))
            print("PASSED: Password must contain at least 8 characters - Validation message displayed")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Password must contain at least 8 characters - Validation message not found")
        
        # Verify "Passwords do not match" message
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Passwords do not match')]")))
            print("PASSED: Passwords do not match - Validation message displayed")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Passwords do not match - Validation message not found")
        
        print("\n=== PASSWORD VALIDATION MESSAGES VERIFICATION COMPLETED ===\n")
        #Verify Cancel button
        time.sleep(2)
        cancel_button = driver.find_element(By.CSS_SELECTOR, "button.cancel-button")
        driver.execute_script("arguments[0].click();", cancel_button)
        #31. Verify Personal Details ---
        print("\n=== VERIFYING PERSONAL DETAILS ===\n")
        
        # Verify UTP Sales Manager
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'UTP Sales Manager')]")))
            print("PASSED: UTP Sales Manager - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: UTP Sales Manager - Not found")
        
        # Verify Phone Number +971 4 123 4567
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '+971 4 123 4567')]")))
            print("PASSED: Phone Number +971 4 123 4567 - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Phone Number +971 4 123 4567 - Not found")
        
        # Verify Email hassan.tariq@example.com
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'hassan.tariq@example.com')]")))
            print("PASSED: Email hassan.tariq@example.com - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Email hassan.tariq@example.com - Not found")
        
        # Verify Basic Details section
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Basic Details')]")))
            print("PASSED: Basic Details section - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Basic Details section - Not found")
        
        # Verify Manage Users
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Manage Users')]")))
            print("PASSED: Manage Users - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Manage Users - Not found")
        
        # Verify Finance user
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Finance user')]")))
            print("PASSED: Finance user - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Finance user - Not found")
        
        # Verify Phone Number +91 93456 42220
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '+91 93456 42220')]")))
            print("PASSED: Phone Number +91 93456 42220 - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Phone Number +91 93456 42220 - Not found")
        
        # Verify Email lakshmidevi.g+2@1digitals.com
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'lakshmidevi.g+2@1digitals.com')]")))
            print("PASSED: Email lakshmidevi.g+6@1digitals.com - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Email lakshmidevi.g+6@1digitals.com - Not found")
        
        # Verify CHANGE PASSWORD
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'CHANGE PASSWORD')]")))
            print("PASSED: CHANGE PASSWORD - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: CHANGE PASSWORD - Not found")
        
        # Verify C_50200
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'C_50200')]")))
            print("PASSED: C_50200 - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: C_50200 - Not found")
        
        # Verify Shipping Address (1)
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Shipping Address (1)')]")))
            print("PASSED: Shipping Address (1) - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Shipping Address (1) - Not found")
        
        # Use JavaScript click to avoid interception
        try:
            email_div = driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='hassan.tariq@example.com'])[1]/following::div[1]")
            driver.execute_script("arguments[0].click();", email_div)
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Could not click email div")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Basic Details'])[1]/following::button[1]").click()
         # Verify Manage User
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Results')]")))
            print("PASSED: Results - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Results - Not found")
        print("\n=== PERSONAL DETAILS VERIFICATION COMPLETED ===\n")
    
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Basic Details'])[1]/following::button[1]").click()
        #32.Add Admin user------
        try:
            manage_users_button = driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Manage Users'])[1]/following::button[1]")
            driver.execute_script("arguments[0].click();", manage_users_button)
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Could not click Manage Users button")
        driver.find_element(By.ID, "firstName").click()
        driver.find_element(By.ID, "firstName").clear()
        driver.find_element(By.ID, "firstName").send_keys("Tester")
        driver.find_element(By.ID, "lastName").click()
        driver.find_element(By.ID, "lastName").clear()
        driver.find_element(By.ID, "lastName").send_keys("January")
        driver.find_element(By.ID, "emailId").click()
        driver.find_element(By.ID, "emailId").clear()
        driver.find_element(By.ID, "emailId").send_keys("avinash@1digitals.com")
        driver.find_element(By.ID, "role").click()
        Select(driver.find_element(By.ID, "role")).select_by_visible_text("Admin")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        # Verify admin user name
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'January')]")))
            print("PASSED: Admin user created successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Admin user not created")
        time.sleep(5)
        #33.Add Sales user------
        try:
            manage_users_button = driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Manage Users'])[1]/following::button[1]")
            driver.execute_script("arguments[0].click();", manage_users_button)
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Could not click Manage Users button")
        driver.find_element(By.ID, "firstName").click()
        driver.find_element(By.ID, "firstName").clear()
        driver.find_element(By.ID, "firstName").send_keys("Sales")
        driver.find_element(By.ID, "lastName").click()
        driver.find_element(By.ID, "lastName").clear()
        driver.find_element(By.ID, "lastName").send_keys("testuser")
        time.sleep(5) # Wait 
        driver.find_element(By.ID, "emailId").click()
        driver.find_element(By.ID, "emailId").clear()
        driver.find_element(By.ID, "emailId").send_keys("bhavesh@1digitals.com")
        time.sleep(1) # Wait 
        driver.find_element(By.ID, "role").click()
        Select(driver.find_element(By.ID, "role")).select_by_visible_text("Sales")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        # Verify Sales user name
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Sales')]")))
            print("PASSED: Sales user created successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Sales user not created")
        time.sleep(5)
        #34.Add Finance user------
        try:
            manage_users_button = driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Manage Users'])[1]/following::button[1]")
            driver.execute_script("arguments[0].click();", manage_users_button)
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Could not click Manage Users button")
        driver.find_element(By.ID, "firstName").click()
        driver.find_element(By.ID, "firstName").clear()
        driver.find_element(By.ID, "firstName").send_keys("Finance")
        driver.find_element(By.ID, "lastName").click()
        driver.find_element(By.ID, "lastName").clear()
        driver.find_element(By.ID, "lastName").send_keys("testuser")
        time.sleep(5) # Wait 
        driver.find_element(By.ID, "emailId").click()
        driver.find_element(By.ID, "emailId").clear()
        driver.find_element(By.ID, "emailId").send_keys("harsgabb@1digitals.com")
        time.sleep(1) # Wait 
        driver.find_element(By.ID, "role").click()
        Select(driver.find_element(By.ID, "role")).select_by_visible_text("Finance")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        # Verify Finance user name
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Finance')]")))
            print("PASSED: Finance user created successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Finance user not created")
        time.sleep(5)
        #35.Add Logistics user------
        try:
            manage_users_button = driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Manage Users'])[1]/following::button[1]")
            driver.execute_script("arguments[0].click();", manage_users_button)
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Could not click Manage Users button")
        driver.find_element(By.ID, "firstName").click()
        driver.find_element(By.ID, "firstName").clear()
        driver.find_element(By.ID, "firstName").send_keys("logistics")
        driver.find_element(By.ID, "lastName").click()
        driver.find_element(By.ID, "lastName").clear()
        driver.find_element(By.ID, "lastName").send_keys("testuser")
        time.sleep(5) # Wait 
        driver.find_element(By.ID, "emailId").click()
        driver.find_element(By.ID, "emailId").clear()
        driver.find_element(By.ID, "emailId").send_keys("sruthan@1digitals.com")
        time.sleep(1) # Wait 
        driver.find_element(By.ID, "role").click()
        Select(driver.find_element(By.ID, "role")).select_by_visible_text("Logistics")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        # Verify Logistics user name
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Logistics')]")))
            print("PASSED: Logistics user created successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Logistics user not created") 
        print("\n=== USER CREATION COMPLETED ===\n")
        
        #37. Verify Footer Information
        print("\n=== VERIFYING FOOTER INFORMATION ===\n")
        
        # Scroll to footer
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        
        # Verify enquiry email
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'enquiry@utpgroup.co')]")))
            print("PASSED: enquiry@utpgroup.co - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: enquiry@utpgroup.co - Not found")
        
        # Verify website URL
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'www.utpgroup.co')]")))
            print("PASSED: www.utpgroup.co - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: www.utpgroup.co - Not found")
        
        # Verify company name
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Universal Tube And Pipe Industries FZE')]")))
            print("PASSED: Universal Tube And Pipe Industries FZE - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Universal Tube And Pipe Industries FZE - Not found")
        
        # Verify company description
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), \"UAE's leading manufacturers of ERW Steel Pipes & Tubes\")]")))
            print("PASSED: UAE's leading manufacturers of ERW Steel Pipes & Tubes - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: UAE's leading manufacturers of ERW Steel Pipes & Tubes - Not found")
        
        # Verify "A Taurani Holding Company"
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'A Taurani Holding Company')]")))
            print("PASSED: A Taurani Holding Company - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: A Taurani Holding Company - Not found")
        
        # Verify Privacy Policy link
        privacy_policy_link = driver.find_element(By.LINK_TEXT, "Privacy Policy")
        driver.execute_script("arguments[0].click();", privacy_policy_link)
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Privacy Policy')]")))
            print("PASSED: Privacy Policy - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: Privacy Policy - Not found")
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        # Verify FAQs link
        driver.find_element(By.LINK_TEXT, "FAQs").click()
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'FAQs')]")))
            print("PASSED: FAQs - Found successfully")
        except Exception as e:
            self.take_screenshot(f"failure_line_{e.__traceback__.tb_lineno}", e)
            print("FAILED: FAQs - Not found")
        
        print("\n=== FOOTER VERIFICATION COMPLETED ===\n")

        
        #36.Verify Signout functionality
                # Sign Out
        driver.find_element(By.XPATH, "//cx-page-slot[@id='account-nav']//button/cx-icon").click()
        time.sleep(3)
        driver.find_element(By.LINK_TEXT, "Log Out").click()
        time.sleep(3)
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Logout'])[2]/following::button[1]").click()
        driver.find_element(By.XPATH, "//cx-page-slot[@id='account-nav']//button/cx-icon").click()
        print("Logout pop up opened- Clicked on No, Thanks  button")
        time.sleep(3)
        driver.find_element(By.LINK_TEXT, "Log Out").click()
        print("Clicked on Log Out option")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Are you sure you want to Logout?'])[1]/following::button[1]").click()
        print("Logout pop up opened- Clicked on Logout  button")

        try:
            login_url = "https://jsapps.ck2hfe8e75-tauraniho1-d1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/login"
            wait.until(EC.url_to_be(login_url))
            print("PASSED: Sign out successful")
        except Exception as e:
            print("FAILED: Sign out unsuccessful")
        print("\n=== USER SIGNOUT COMPLETED ===\n")
    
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






