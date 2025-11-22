import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import alert_is_present

driver = webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Alerts.html")
time.sleep(5)
driver.find_element(By.XPATH,'//button[@onclick="alertbox()"]').click()
a = driver.switch_to.alert
a.accept()
time.sleep(5)

driver.find_element(By.XPATH,'//a[@href="#CancelTab"]').click()
driver.find_element(By.XPATH,'//button[@onclick="confirmbox()"]').click()
a.dismiss()
time.sleep(5)

driver.find_element(By.XPATH,'//a[@href="#Textbox"]').click()
driver.find_element(By.XPATH,'//button[@onclick="promptbox()"]').click()
a.send_keys("Sunil")
a.accept()
time.sleep(5)


