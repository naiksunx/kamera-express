import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
time.sleep(5)

#login
driver.find_element(By.XPATH,'//input[@placeholder="Username"]').send_keys("Admin")
driver.find_element(By.XPATH,'//input[@placeholder="Password"]').send_keys("admin123")
driver.find_element(By.XPATH,'//button[@type="submit"]').click()
time.sleep(2)

driver.back()
time.sleep(5)
driver.forward()
time.sleep(5)
driver.refresh()
time.sleep(5)