import pytest
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Load CSV data directly for parameterization (NO FIXTURE)
def get_test_data():
    df = pd.read_csv('test_data.csv')
    return df.to_dict('records')

@pytest.mark.selenium
@pytest.mark.parametrize("username, password, expected", [
    ("student@practice.com", "Password123", "Success"),
    ("user@example.com", "wrongpass", "Fail"),
    ("invalid@invalid.com", "invalidpass", "Fail"),
])
def test_login_csv(username, password, expected):
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        driver.get("https://practicetestautomation.com/practice-test-login/")
        
        driver.find_element(By.ID, "username").send_keys(username)
        driver.find_element(By.ID, "password").send_keys(password)
        driver.find_element(By.ID, "submit").click()
        
        current_url = driver.current_url
        if expected == "Success":
            assert "logged-in-successfully" in current_url
            print(f"✅ PASS: {username}")
        else:
            assert "practice-test-login" in current_url
            print(f"❌ FAIL: {username} (as expected)")
            
    finally:
        driver.quit()
