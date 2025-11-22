import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://uncodemy.com/")
time.sleep(2)
driver.maximize_window()

ct = driver.find_element(By.XPATH,"//span[@id='categoriesBtn']")
a= ActionChains(driver)
a.move_to_element(ct).perform()
time.sleep(2)

st = driver.find_element(By.XPATH,"//body/nav[@id='main-nav']/div[@class='nav-container']/div[@class='categories']/nav[@class='navr']/menu[@id='categories-menu']/menuitem[@label='drop']/menu[@class='hii']/menuitem[3]/a[1]")
a.move_to_element(st).perform()
time.sleep(2)

driver.find_element(By.XPATH,"//a[normalize-space()='Automation Testing']")
time.sleep(2)
