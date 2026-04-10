from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_sauce_login():
    # 1. Initialize the Chrome Browser
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        # 2. Open the website
        driver.get("https://www.saucedemo.com/")

        # 3. Locate Username and Enter text
        driver.find_element(By.ID, "user-name").send_keys("standard_user")

        # 4. Locate Password and Enter text
        driver.find_element(By.ID, "password").send_keys("secret_sauce")

        # 5. Click Login
        driver.find_element(By.ID, "login-button").click()

        # 6. Verification: Check if we reached the inventory page
        time.sleep(2) # Brief pause to see the result
        assert "inventory.html" in driver.current_url
        print("Login Test Passed!")

    except Exception as e:
        print(f"Test Failed: {e}")

    finally:
        # 7. Close the browser
        driver.quit()

if __name__ == "__main__":
    test_sauce_login()