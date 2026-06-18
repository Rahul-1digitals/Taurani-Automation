# -*- coding: utf-8 -*-
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def inspect_utp_elements():
    """Inspect UTP page elements to find clean selectors"""
    
    options = webdriver.ChromeOptions()
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 10)
    
    try:
        # Navigate to UTP
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/login")
        
        # Login (you'll need to complete this manually)
        print("Please complete the login manually...")
        input("Press Enter after login is complete...")
        
        # Navigate to orders page
        driver.get("https://jsapps.ck2hfe8e75-tauraniho1-s1-public.model-t.cc.commerce.ondemand.com/utp-spa/en/USD/my-account/orders")
        
        # Wait for page to load
        time.sleep(3)
        
        print("\n=== ELEMENT INSPECTION RESULTS ===\n")
        
        # Find all input elements
        inputs = driver.find_elements(By.TAG_NAME, "input")
        print("INPUT ELEMENTS:")
        for i, inp in enumerate(inputs):
            try:
                placeholder = inp.get_attribute("placeholder")
                name = inp.get_attribute("name")
                id_attr = inp.get_attribute("id")
                class_attr = inp.get_attribute("class")
                print(f"  {i+1}. Placeholder: '{placeholder}' | Name: '{name}' | ID: '{id_attr}' | Class: '{class_attr}'")
                print(f"     Selector suggestions:")
                if placeholder:
                    print(f"       By.XPATH: //input[@placeholder='{placeholder}']")
                if name:
                    print(f"       By.NAME: {name}")
                if id_attr:
                    print(f"       By.ID: {id_attr}")
                print()
            except:
                pass
        
        # Find all buttons
        buttons = driver.find_elements(By.TAG_NAME, "button")
        print("BUTTON ELEMENTS:")
        for i, btn in enumerate(buttons):
            try:
                text = btn.text.strip()
                btn_type = btn.get_attribute("type")
                class_attr = btn.get_attribute("class")
                print(f"  {i+1}. Text: '{text}' | Type: '{btn_type}' | Class: '{class_attr}'")
                print(f"     Selector suggestions:")
                if text:
                    print(f"       By.XPATH: //button[normalize-space()='{text}']")
                if btn_type:
                    print(f"       By.XPATH: //button[@type='{btn_type}']")
                print()
            except:
                pass
        
        # Find all select dropdowns
        selects = driver.find_elements(By.TAG_NAME, "select")
        print("SELECT (DROPDOWN) ELEMENTS:")
        for i, sel in enumerate(selects):
            try:
                name = sel.get_attribute("name")
                id_attr = sel.get_attribute("id")
                class_attr = sel.get_attribute("class")
                print(f"  {i+1}. Name: '{name}' | ID: '{id_attr}' | Class: '{class_attr}'")
                print(f"     Selector suggestions:")
                if name:
                    print(f"       By.NAME: {name}")
                if id_attr:
                    print(f"       By.ID: {id_attr}")
                print()
            except:
                pass
        
        # Find navigation links
        links = driver.find_elements(By.TAG_NAME, "a")
        print("NAVIGATION LINKS:")
        for i, link in enumerate(links[:10]):  # Show first 10 to avoid overload
            try:
                text = link.text.strip()
                href = link.get_attribute("href")
                if text and "finance" in text.lower():
                    print(f"  {i+1}. Finance Link: Text='{text}' | Href='{href}'")
                    print(f"       By.XPATH: //a[contains(text(), '{text}')]")
                elif text and "track" in text.lower():
                    print(f"  {i+1}. Track Link: Text='{text}' | Href='{href}'")
                    print(f"       By.XPATH: //a[contains(text(), '{text}')]")
                elif text and "document" in text.lower():
                    print(f"  {i+1}. Document Link: Text='{text}' | Href='{href}'")
                    print(f"       By.XPATH: //a[contains(text(), '{text}')]")
            except:
                pass
        
        print("\n=== SAMPLE CODE USING CLEAN SELECTORS ===\n")
        print("# Example code based on inspection results:")
        print("""
# Search functionality
driver.find_element(By.XPATH, "//input[@placeholder='PO Number']").send_keys("BM-LPO1005678")
driver.find_element(By.XPATH, "//input[@placeholder='BL Number']").send_keys("MEDUH9027598")
driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()

# Navigation
driver.find_element(By.XPATH, "//a[contains(text(), 'Finance')]").click()
driver.find_element(By.XPATH, "//a[contains(text(), 'Track')]").click()
driver.find_element(By.XPATH, "//a[contains(text(), 'Document')]").click()
""")
        
        input("\nPress Enter to close browser...")
        
    except Exception as e:
        print(f"Error during inspection: {e}")
        input("\nPress Enter to close browser...")
    finally:
        driver.quit()

if __name__ == "__main__":
    inspect_utp_elements()
