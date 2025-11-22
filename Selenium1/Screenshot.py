import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
print(driver.title)
print(driver.current_url)
driver.maximize_window() # it maximizes window
time.sleep(2)
driver.find_element(By.XPATH,"//input[@placeholder='Username']").send_keys("Admin")
time.sleep(5)
driver.find_element(By.XPATH,"//input[@placeholder='Password']").send_keys("admin123")
time.sleep(5)
driver.save_screenshot("s1.png")
driver.find_element(By.XPATH,"//button[@type='submit']").click()
time.sleep(2)