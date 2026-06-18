# -*- coding: utf-8 -*-
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import NoAlertPresentException
import unittest, time, re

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
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/")
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Homepage'])[2]/following::span[1]").click()
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Order Status'])[1]/following::span[1]").click()
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Track Shipments'])[1]/following::span[1]").click()
        driver.find_element(By.XPATH, "//header[@id='cx-header']/cx-page-layout/cx-page-slot[2]/cx-banner/cx-generic-link/a").click()
        driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Finance'])[1]/following::span[1]").click()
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
