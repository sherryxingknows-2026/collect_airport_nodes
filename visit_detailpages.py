from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time, re

# ✅ 开启无头模式
options = Options()
options.add_argument("--headless=new")   # 推荐新版本写法
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")

driver = webdriver.Chrome(options=options)

driver.get("https://guatizi.com/sites/160.html/")
time.sleep(3)

urls = []

start = driver.find_element(By.XPATH, "//p[.//strong[contains(text(),'地址')]]")

# 当前节点
urls.extend(re.findall(r'https?://[^\s]+', start.text))

elements = start.find_elements(By.XPATH, "following-sibling::p")

for el in elements:
    text = el.text.strip()
    found = re.findall(r'https?://[^\s]+', text)
    if found:
        urls.extend(found)

print(urls)

driver.quit()