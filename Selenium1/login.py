import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
print(driver.title)
print(driver.current_url)
driver.maximize_window() # it maximizes window
time.sleep(2)
#driver.quit() # to quit browser selenium has some issue only Chrome browser automatically close other not for example Edge, Ie, Firefox

#login
driver.find_element(By.XPATH,'//input[@placeholder="Username"]').send_keys("Admin")
driver.find_element(By.XPATH,'//input[@placeholder="Password"]').send_keys("admin123")
driver.find_element(By.XPATH,'//button[@type="submit"]').click()
time.sleep(5)






