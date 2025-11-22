import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://demoblaze.com/")
print(driver.title)
print(driver.current_url)
driver.maximize_window() # it maximizes window
time.sleep(2)

# refresh the page by clicking on product store or home
driver.find_element(By.XPATH,"//a[@id='nava']").click()
time.sleep(2)

# login
driver.find_element(By.XPATH,"//a[@id='login2']").click()
time.sleep(2)
driver.find_element(By.XPATH,'//input[@id="loginusername"]').send_keys("sunilrathodn999@gmail.com")
driver.find_element(By.XPATH,'//input[@id="loginpassword"]').send_keys("Naik@2025")
driver.find_element(By.XPATH,'//button[@onclick="logIn()"]').click()
time.sleep(5)

# Buy laptop
driver.find_element(By.XPATH,'(//a[@id="itemc"])[2]').click()
time.sleep(2)
driver.find_element(By.XPATH,'(//a[@href="prod.html?idp_=11"])[2]').click()
time.sleep(2)
driver.find_element(By.XPATH,'//a[@onclick="addToCart(11)"]').click()
time.sleep(2)
driver.switch_to.alert.accept()
time.sleep(2)
driver.find_element(By.XPATH,"//a[@id='cartur']").click()
time.sleep(2)
driver.find_element(By.XPATH,'//a[@href="#"]').click()
time.sleep(2)

