from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)
driver.get("https://www.youtube.com")

print(driver.title)

search = driver.find_element(By.NAME, "search_query")
search.send_keys("Python Selenium tutorial")
search.send_keys(Keys.RETURN)
time.sleep(10)
driver.quit()
