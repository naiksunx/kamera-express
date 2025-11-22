import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://www.facebook.com/")
time.sleep(2)
driver.maximize_window()

driver.find_element(By.XPATH,'//a[@title="Take a look at Instagram"]').click()
time.sleep(2)
windows = driver.window_handles
driver.switch_to.window(windows[1])
time.sleep(2)
driver.find_element(By.XPATH,'//input[@aria-label="Phone number, username, or email"]').send_keys("admin")
