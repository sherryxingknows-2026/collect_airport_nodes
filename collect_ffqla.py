from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pandas as pd
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse
from datetime import datetime

# -------------------- Selenium 配置 --------------------
options = webdriver.ChromeOptions()
options.add_argument("--headless=new")  # 无头模式

now = datetime.now()
today_str = now.strftime("%Y%m%d")

driver = webdriver.Chrome(options=options)
driver.get("https://www.ffqla.com/airportlist")
time.sleep(5)  # 等待页面加载完成

# -------------------- 抓取数据 --------------------
data = []

elements = driver.find_elements(By.XPATH, "//a[contains(@class,'sites-body')]")

for el in elements:
    title = el.get_attribute("title")
    real_url = el.get_attribute("data-url")

    if title and real_url:
        data.append((title, real_url))

driver.quit()  # 关闭浏览器

# -------------------- 去重 --------------------
data_unique = list(dict.fromkeys(data))  # 保持顺序去重

# -------------------- 保存为表格 --------------------
df = pd.DataFrame(data_unique, columns=["机场", "链接地址"])
#df.to_csv("ffq_airport_list_clean"+today_str+".csv", index=False, encoding="utf-8-sig")
df.to_excel("ffq_airport_list_clean_"+today_str+".xlsx", index=False)

print("保存完成，共抓取 {} 条数据（去重并清理 code 参数）".format(len(data_unique)))
