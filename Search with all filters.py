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
        self.driver = webdriver.Firefox()
        self.driver.implicitly_wait(30)
        self.base_url = "https://www.google.com/"
        self.verificationErrors = []
        self.accept_next_alert = True
    
    def test_app_dynamics_job(self):
        driver = self.driver
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")
        driver.find_element_by_xpath("//input[@type='text']").click()
        driver.find_element_by_xpath("//input[@type='text']").clear()
        driver.find_element_by_xpath("//input[@type='text']").send_keys("BM-LPO1005461-Q2-Uk Stock-April")
        driver.find_element_by_xpath("//div[2]/input").click()
        driver.find_element_by_xpath("//div[2]/input").clear()
        driver.find_element_by_xpath("//div[2]/input").send_keys("10390045")
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]").click()
        Select(driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Port Of Discharge'])[1]/following::select[1]")).select_by_visible_text("Felixstowe")
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]").click()
        Select(driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::select[1]")).select_by_visible_text("In Progress")
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Delivery Status'])[1]/following::button[1]").click()
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)=concat('Feb', \"'\", '25')])[1]/following::button[1]").click()
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/order/38261")
        driver.find_element_by_xpath("(.//*[normalize-space(text()) and normalize-space(.)='Purchase Order Date:'])[1]/following::span[1]").click()
    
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
