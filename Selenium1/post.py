import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
print(driver.title)
print(driver.current_url)
driver.maximize_window() # it maximizes window
time.sleep(2)
#driver.quit() to quit browser selenium has some issue only Chrome browser automatically close other not for example Edge, Ie, Firefox

#login
driver.find_element(By.XPATH,  '//input[@placeholder="username"]').send_keys("Admin")
driver.find_element(By.XPATH,  '//input[@placeholder="Password"]').send_keys("admin123")
driver.find_element(By.XPATH,  '//button[@type="submit"]').click()
time.sleep(5)

# buzz
driver.find_element(By.XPATH,"//span[@class='oxd-text oxd-text--span oxd-main-menu-item--name'][normalize-space()='Buzz')").click()
time.sleep(5)
driver.find_element(By.XPATH,  '//textarea[@class="oxd-Buzz-post-input"]').send_keys("Sunil")
driver.find_element(By.XPATH,  "//button[@type='submit']").click()
time.sleep(5)


