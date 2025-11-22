import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://www.globalsqa.com/demo-site/draganddrop/#google_vignette")
time.sleep(5)
driver.maximize_window()

# frame path
f = driver.find_element(By.XPATH,"//iframe[@class='demo-frame']")
driver.switch_to.frame(f)

i = driver.find_element(By.XPATH,"//img[@alt='The peaks of High Tatras']")
t = driver.find_element(By.XPATH,"//div[@id='trash']")
a = ActionChains(driver)
a.drag_and_drop(i,t).perform()
time.sleep(2)

i1 = driver.find_element(By.XPATH,"//img[@alt='The chalet at the Green mountain lake']")
a = ActionChains(driver)
a.drag_and_drop(i1,t).perform()
time.sleep(2)

i2 = driver.find_element(By.XPATH,"//img[@alt='Planning the ascent']")
a = ActionChains(driver)
a.drag_and_drop(i2,t).perform()
time.sleep(2)

i3 = driver.find_element(By.XPATH,"//img[@alt='On top of Kozi kopka']")
a = ActionChains(driver)
a.drag_and_drop(i3,t).perform()
time.sleep(2)