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

EXCEL_PATH = r"D:\pythonprojects\collect_airportnodes\conf\airport_node-2-邢.xlsx"
EMAIL = "chaxianbanmeidian@163.com"
PASSWORD = "nm,./123"

options = webdriver.ChromeOptions()
options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
driver = webdriver.Chrome(options=options)

driver.execute_cdp_cmd("Network.enable", {})
driver.execute_cdp_cmd("Network.setExtraHTTPHeaders", {"headers": {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    "Accept": "application/json,text/html,application/xhtml+xml,*/*;q=0.8",
}})

wb = openpyxl.load_workbook(EXCEL_PATH)
ws = wb.active
def extract_subscribe(obj, result):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if "subscribe" in k.lower():
                result[k] = v
            else:
                extract_subscribe(v, result)
    elif isinstance(obj, list):
        for item in obj:
            extract_subscribe(item, result)


for i, row in enumerate(ws.iter_rows(min_row=1), start=1):
    airport_node = row[0].value
    airport_url = row[1].value
    if not airport_url:
        continue

    print(f"\n处理: {airport_node} -> {airport_url}")

    ####------------访问 airport_url---------------------------
    try:
        driver.set_page_load_timeout(30)
        driver.get(airport_url)
    except Exception as e:
        print(f"  页面加载超时，跳过: {e}")
        driver.execute_script("window.stop();")
        ws.cell(row=row[0].row, column=3).value = "超时"
        continue

    # 等待页面返回200，收到立即继续，最多等30秒
    _pre_logs = []
    _deadline = time.time() + 30
    _base_url = airport_url.split("#")[0]
    _got_200 = False
    while not _got_200:
        for _entry in driver.get_log("performance"):
            _pre_logs.append(_entry)
            try:
                _msg = json.loads(_entry["message"])["message"]
                if (
                    _msg.get("method") == "Network.responseReceived"
                    and _msg["params"]["response"].get("status") == 200
                    and _base_url in _msg["params"]["response"].get("url", "")
                ):
                    _got_200 = True
            except Exception:
                pass
        if _got_200 or time.time() >= _deadline:
            break
        time.sleep(1)
    if not _got_200:
        print("  页面未返回200，已等待30秒")

    wait = WebDriverWait(driver, 20)

    ####------------登录---------------------------
    try:
        email_input = wait.until(EC.presence_of_element_located((
            By.XPATH,
            "//input[contains(@placeholder,'邮箱') or contains(@placeholder,'邮件') or contains(@placeholder,'email') or contains(@placeholder,'user') or contains(@placeholder,'用户')"
            " or @type='email' or @id='email' or @name='Email']"
        )))
        password_input = driver.find_element(
            By.XPATH,
            "//input[contains(@placeholder,'密码') or contains(@placeholder,'password')"
            " or @type='password']"
        )
        email_input.clear()
        email_input.send_keys(EMAIL)
        password_input.clear()
        password_input.send_keys(PASSWORD)

        #login_btn = driver.find_element(By.XPATH, "//button")
        login_btn = driver.find_element(By.XPATH, "//button[@type='submit' or @type='login']")
        login_btn.click()
        time.sleep(5)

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

        time.sleep(3)
    except Exception as e:
        print(f"  登录失败，跳过: {e}")
        ws.cell(row=row[0].row, column=3).value = "登录失败"
        continue

    ####------------从网络响应中提取 subscribe 相关字段---------------------------
    subscribe_data = {}
    logs = _pre_logs + driver.get_log("performance")

    for entry in logs:
        try:
            msg = json.loads(entry["message"])["message"]
            if msg.get("method") != "Network.responseReceived":
                continue
            request_id = msg["params"]["requestId"]
            content_type = msg["params"]["response"].get("mimeType", "")

            try:
                response = driver.execute_cdp_cmd(
                    "Network.getResponseBody", {"requestId": request_id}
                )
                body = response.get("body", "")
                if "subscribe" not in body and "订阅" not in body:
                    continue
                if "json" in content_type:
                    data = json.loads(body)
                    extract_subscribe(data, subscribe_data)
                elif "html" in content_type:
                    soup = BeautifulSoup(body, "html.parser")
                    for el in soup.select("[data-clipboard-text]"):
                        clip_url = el.get("data-clipboard-text", "")
                        text = el.get_text(strip=True)
                        if "subscribe" in clip_url or "订阅" in text:
                            subscribe_data[text or clip_url] = clip_url
                    for url in re.findall(r'https?://\S+subscribe\S+', body):
                        subscribe_data[url] = url
            except Exception:
                pass
        except Exception:
            pass

    ####------------兜底：点击文本含"订阅"的按钮再次抓取---------------------------
    if not subscribe_data:
        try:
            sub_btn = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((
                By.XPATH, "//button[contains(., '订阅')]"
            )))
            pyperclip.copy("")  # 清空剪贴板防止读到旧值
            sub_btn.click()
            time.sleep(2)
            clip = pyperclip.paste()
            print(clip)
            if clip:
                subscribe_data["subscribe"] = clip
        except Exception:
            pass

    ####------------保存结果到第三列---------------------------
    if subscribe_data:
        val = subscribe_data.get("subscribe_url") or subscribe_data.get("subscribe") or subscribe_data
        result_str = val if isinstance(val, str) else json.dumps(val, ensure_ascii=False)
        print(f"  结果: {result_str}")
    else:
        result_str = ""
        print("  未找到 subscribe 相关字段")

    ws.cell(row=row[0].row, column=3).value = result_str

    if i % 10 == 0:
        wb.save(EXCEL_PATH)
        print(f"  已处理 {i} 个，中间保存完成")

wb.save(EXCEL_PATH)
print("\nExcel 已保存")
driver.quit()
