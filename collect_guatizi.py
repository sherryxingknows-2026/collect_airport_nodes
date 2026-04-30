from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import pandas as pd
import time,re
from datetime import datetime
from urllib.parse import urlparse
import ipaddress
from check_input import  check_input

# -------------------- Selenium 配置 --------------------
options = webdriver.ChromeOptions()
options.add_argument("--headless=new")
driver = webdriver.Chrome(options=options)

now = datetime.now()
today_str = now.strftime("%Y%m%d")

# -------------------- 第一步：抓取 airport_node 和 links-1 --------------------
driver.get("https://guatizi.com")  # 替换为主页面 URL
time.sleep(5)

data = []

elements = driver.find_elements(By.XPATH, "//a[contains(@class,'xe-widget')]")

for el in elements:
    # 机场名称
    name_el = el.find_element(By.TAG_NAME, "strong")
    airport_node = name_el.text.strip() if name_el else ""

    # 一级链接
    links_1 = el.get_attribute("href").strip() if el else ""

    if airport_node and links_1:
        data.append((airport_node, links_1))
    print(airport_node,links_1)

data_unique = list(dict.fromkeys(data))
print(f"抓取完成，共 {len(data_unique)} 条数据")

#测试数据
#data_unique=[["wget","https://guatizi.com/sites/17.html/"],["MESL","https://guatizi.com/sites/71.html/"]]

#-------------------- 第二步：抓取 links-2 --------------------
# 关键字匹配
final_data = []
keywords = ["官方", "官网", "备选","地址","网址"]
for airport_node, links_1 in data_unique:
    driver.get(links_1)
    time.sleep(3)  # 等待页面加载
    print("正在搜集节点"+airport_node+"......")
    # 抓取页面所有 <p> 标签文本
    p_elements = driver.find_elements(By.TAG_NAME, "p")
    links_2 = []

    for p in p_elements:
        text = p.text.strip()
        # 如果包含关键字或是 URL 格式
        if any(kw in text for kw in keywords) or text.startswith("http") or text.startswith("https"):
            print("text:",text)
            matches=check_input(text)
            if (matches):
                links_2.append(matches)
    if links_2:
        links_str = "\n".join(links_2[0])  # 或用 ", ".join(links_2)
        print("links-2:",links_2)
        final_data.append((airport_node,links_str))

####退出浏览器
driver.quit()

# -------------------- 第三步：去重并保存 --------------------
# 去重 airport_node + links_2
#final_data_unique = list(dict.fromkeys(final_data))
df = pd.DataFrame(final_data, columns=["机场", "链接地址"])
#df.to_csv("guatizi_airport_links_"+today_str+".csv", index=False, encoding="utf-8-sig")
df.to_excel("guatizi_airport_list_clean_"+today_str+".xlsx", index=False)

print(f"抓取完成，共 {len(final_data)} 条数据")
