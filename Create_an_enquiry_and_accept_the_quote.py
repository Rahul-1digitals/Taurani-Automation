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

#Logout   
        try:
            self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Documents'])[1]/following::*[name()='svg'][1]").click()
            time.sleep(3)
            # Use JavaScript to click logout button to avoid ElementNotInteractableException
            logout_button = self.driver.find_element(By.XPATH, "//div[@id='My-Account']/ul/li[2]/button")
            self.driver.execute_script("arguments[0].click();", logout_button)
            time.sleep(3)
            try:
                self.driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Are you sure you want to Logout?'])[1]/following::button[1]").click()
                print("PASSED: Logout completed successfully")
            except:
                print("WARNING: Could not find logout confirmation button")
        except Exception as e:
            print(f"WARNING: Logout process failed - {e}")
        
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
