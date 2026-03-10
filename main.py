from selenium.webdriver.ie.webdriver import WebDriver
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

def login_user(email, password):
    wait = WebDriverWait(driver, 10)

    try:
        login_btn = wait.until(
            EC.element_to_be_clickable((By.ID, "login-button"))
        )
        login_btn.click()

        login_email = wait.until(
            EC.visibility_of_element_located((By.ID, "email-input"))
        )
        login_email.send_keys(email)

        login_password = wait.until(
            EC.visibility_of_element_located((By.ID, "password-input"))
        )
        login_password.send_keys(password)

        submit_btn = wait.until(
            EC.element_to_be_clickable((By.ID, "submit-button"))
        )
        submit_btn.click()

        # IMPORTANT: wait for schedule page to load
        wait.until(
            EC.presence_of_element_located((By.XPATH, "//button[contains(text(),'Book Class')]"))
        )

    except Exception as e:
        print("Not able to login. An error occurred:", e)

    else:
        print("Logged in successfully")

def check_buttons():
    buttons = driver.find_elements(
        By.XPATH,
        "//button[contains(text(),'Book Class') or contains(text(),'Join Waitlist')]"
    )

    print(len(buttons))

    for button in buttons:
        print(button.text)
        button.click()

TARGET_URL = "https://appbrewery.github.io/gym/"
EMAIL_GYM = "abc@abc.com"
PASSWORD_GYM = "Xpto123!"

user_data_dir = os.path.join(os.getcwd(), "chrome_profile")

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
chrome_options.add_argument(f"--user-data-dir={user_data_dir}")

driver: WebDriver = webdriver.Chrome(options=chrome_options)
driver.get(TARGET_URL)

login_user(email=EMAIL_GYM, password=PASSWORD_GYM)
check_buttons()


