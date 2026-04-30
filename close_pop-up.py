import json
import re
import time
import openpyxl
import pyperclip
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup 

 # 循环处理多次弹窗（浏览器原生弹窗 + 页面内模态弹窗）
for _ in range(5):
    dismissed = False
    try:
        alert = driver.switch_to.alert
        alert.accept()
        dismissed = True
    except Exception:
        pass
    try:
        confirm_btn = WebDriverWait(driver, 3).until(EC.element_to_be_clickable((
            By.XPATH,
            "//button[contains(text(),'确认') or contains(text(),'确定') or contains(text(),'知道了') or contains(text(),'OK') or contains(text(),'ok') or contains(text(),'稍后') or contains(text(),'关闭')]"
            " | //*[contains(@class,'close') or contains(@class,'modal-close') or @aria-label='Close' or @aria-label='close']"
        )))
        confirm_btn.click()
        dismissed = True
    except Exception:
        pass
    if not dismissed:
        break
    time.sleep(2)