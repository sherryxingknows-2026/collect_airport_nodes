from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import pandas as pd
import time,re


# --------------------------
# Chrome 配置
# --------------------------
# ✅ 开启无头模式
options = Options()
options.add_argument("--headless=new")   # 推荐新版本写法
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")

driver = webdriver.Chrome(options=options)

# --------------------------
# 打开首页
# --------------------------
url = "https://guatizi.com/#term-4"
driver.get(url)
time.sleep(5)  # 等待 JS 渲染

# 滚动页面，确保加载所有机场
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(3)

# --------------------------
# 抓取所有机场卡片的名称和链接
# --------------------------
airport_cards = driver.find_elements(By.CSS_SELECTOR, "a[href*='/sites/'], a[href*='/go/']")

# 先保存到列表，避免 StaleElementReferenceException
cards_info = []
seen_names = set()

for card in airport_cards:
    name = card.text.strip()
    href = card.get_attribute("href")
    if name and href and name not in seen_names:
        cards_info.append((name, href))
        seen_names.add(name)  # 标记为已存在

print(f"共找到 {len(cards_info)} 个不重复的机场卡片")

for idx, (title, detail_link) in enumerate(cards_info, 1):
    print(f"正在抓取第 {idx} 个机场: {title}")
    print(detail_link)

