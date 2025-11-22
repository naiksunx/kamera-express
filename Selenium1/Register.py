import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Register.html")
driver.maximize_window() # it maximizes window
time.sleep(2)

# resister
driver.find_element(By.XPATH,'//input[@placeholder="First Name"]').send_keys("Sunil")
driver.find_element(By.XPATH,'//input[@placeholder="Last Name"]').send_keys("Naik")
driver.find_element(By.XPATH,'//textarea[@ng-model="Adress"]').send_keys("Bangalore")
driver.find_element(By.XPATH,'//input[@ng-model="EmailAdress"]').send_keys("Sunilrathodn999@gmail.com")
driver.find_element(By.XPATH,'//input[@ng-model="Phone"]').send_keys("9739693999")
# select Gender
driver.find_element(By.XPATH,'//input[@ng-model="radiovalue" and @value="Male"]').click()
time.sleep(2)
# select Movies
driver.find_element(By.XPATH,'//input[@id="checkbox1" and @value="Cricket"]').click()

# select languages
driver.find_element(By.XPATH,'//div[@id="msdd"]').click()
time.sleep(2)
driver.find_element(By.XPATH,"//li[@class='ng-scope']/a[text()='English']").click()
driver.find_element(By.XPATH,"//label[text()='Skills']").click()
time.sleep(5)

# select skills dropdown
driver.find_element(By.XPATH,'//select[@id="Skills"]').click()
time.sleep(2)
driver.find_element(By.XPATH,'//select[@id="Skills"]/option[@value="Python"]').click()
driver.find_element(By.XPATH,"//label[text()='Country*']").click()
time.sleep(5)

# select country dropdown
driver.find_element(By.XPATH,"//span[@role='combobox']").click()
time.sleep(2)
driver.find_element(By.XPATH,'//input[@type="search"]').send_keys("india")
time.sleep(2)
driver.find_element(By.XPATH,"//li[text()='India']").click()
time.sleep(2)

# select date of birth
driver.find_element(By.XPATH,"//select[@id='yearbox']").click()
time.sleep(2)
driver.find_element(By.XPATH,'//option[@value="1989"]').click()
time.sleep(2)
driver.find_element(By.XPATH,'//select[@placeholder="Month"]').click()
time.sleep(2)
driver.find_element(By.XPATH,'//option[text()="November"]').click()
time.sleep(2)
driver.find_element(By.XPATH,'//select[@placeholder="Day"]').click()
time.sleep(2)
driver.find_element(By.XPATH,'//option[@value="4"]').click()
time.sleep(2)

# choose photo file
driver.find_element(By.XPATH,"//input[@id='imagesrc']").send_keys("C:/Users/sunil/OneDrive/Desktop")
time.sleep(2)

# password
driver.find_element(By.XPATH,"//input[@id='firstpassword']").send_keys("S@123")
time.sleep(2)
driver.find_element(By.XPATH,"//input[@id='secondpassword']").send_keys("S@123")
driver.find_element(By.XPATH,"//input[@id='firstpassword']").send_keys("S@123")
time.sleep(2)
driver.find_element(By.XPATH,"//button[@id='submitbtn']").click()
time.sleep(2)

