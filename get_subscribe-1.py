import json
import re
import time
import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

EXCEL_PATH = r"D:\pythonprojects\collect_airportnodes\conf\airport_node.xlsx"
EMAIL = "chaxianbanmeidian@163.com"
PASSWORD = "nm,./123"


def get_subscribe_urls_from_page(driver):
    urls = []

    # data-clipboard-text 属性中的订阅链接
    for el in driver.find_elements(By.XPATH, "//*[@data-clipboard-text]"):
        val = el.get_attribute("data-clipboard-text") or ""
        if "subscribe" in val.lower():
            urls.append(val)

    # input 的 value 中含 subscribe
    for el in driver.find_elements(By.XPATH, "//input[@value]"):
        val = el.get_attribute("value") or ""
        if "subscribe" in val.lower():
            urls.append(val)

    # href 含 subscribe 的链接
    for el in driver.find_elements(By.XPATH, "//a[contains(@href,'subscribe')]"):
        href = el.get_attribute("href") or ""
        if href:
            urls.append(href)

    # 页面源码正则
    for url in re.findall(r'https?://[^\s"\'<>]+subscribe[^\s"\'<>]*', driver.page_source):
        urls.append(url)

    return list(dict.fromkeys(urls))  # 去重保序


def get_subscribe_urls_from_logs(driver):
    urls = []
    try:
        for entry in driver.get_log("performance"):
            try:
                msg = json.loads(entry["message"])["message"]
                if msg.get("method") == "Network.requestWillBeSent":
                    url = msg["params"].get("request", {}).get("url", "")
                    if "subscribe" in url.lower():
                        urls.append(url)
            except Exception:
                pass
    except Exception:
        pass
    return urls


def login(driver, airport_url):
    try:
        driver.set_page_load_timeout(30)
        driver.get(airport_url)
    except Exception as e:
        print(f"  页面加载超时: {e}")
        try:
            driver.execute_script("window.stop();")
        except Exception:
            pass
        return False

    time.sleep(5)

    wait = WebDriverWait(driver, 15)
    try:
        email_input = wait.until(EC.presence_of_element_located((
            By.XPATH,
            "//input[@type='email' or @id='email' or @name='email' or @name='Email'"
            " or contains(@placeholder,'邮箱') or contains(@placeholder,'邮件')"
            " or contains(translate(@placeholder,'EMAIL','email'),'email')]"
        )))
        password_input = driver.find_element(
            By.XPATH,
            "//input[@type='password' or contains(@placeholder,'密码')"
            " or contains(translate(@placeholder,'PASSWORD','password'),'password')]"
        )
        email_input.clear()
        email_input.send_keys(EMAIL)
        password_input.clear()
        password_input.send_keys(PASSWORD)
    except Exception as e:
        print(f"  未找到登录表单: {e}")
        return False

    # 找登录按钮：优先带登录相关文字，退而求其次取第一个 button
    try:
        login_btn = driver.find_element(
            By.XPATH,
            "//button[contains(text(),'登录') or contains(text(),'登 录')"
            " or contains(translate(text(),'LOGIN','login'),'login')"
            " or contains(translate(text(),'SIGNIN','signin'),'signin')]"
        )
    except Exception:
        try:
            login_btn = driver.find_element(By.XPATH, "//button[@type='submit']")
        except Exception:
            try:
                login_btn = driver.find_element(By.XPATH, "//button")
            except Exception as e:
                print(f"  未找到登录按钮: {e}")
                return False

    time.sleep(1)
    login_btn.click()
    time.sleep(6)
    return True


def click_subscribe_button(driver):
    wait = WebDriverWait(driver, 15)
    try:
        btn = wait.until(EC.element_to_be_clickable((
            By.XPATH,
            "//*[contains(text(),'订阅')"
            " and (self::button or self::a or self::span or self::div or self::li)]"
        )))
        btn.click()
        time.sleep(3)
        return True
    except Exception as e:
        print(f"  未找到或无法点击订阅按钮: {e}")
        return False


def process_airport(driver, airport_url):
    if not login(driver, airport_url):
        return None

    clicked = click_subscribe_button(driver)
    if not clicked:
        print("  订阅按钮未点击，仍尝试从当前页面提取")

    time.sleep(2)

    urls = get_subscribe_urls_from_page(driver)
    urls += get_subscribe_urls_from_logs(driver)
    return list(dict.fromkeys(urls))


def main():
    wb = openpyxl.load_workbook(EXCEL_PATH)
    ws = wb.active

    options = webdriver.ChromeOptions()
    options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
    driver = webdriver.Chrome(options=options)

    try:
        for row in ws.iter_rows(min_row=2):
            airport_node = row[0].value
            airport_url = row[1].value
            print(airport_url)
            if not airport_url:
                continue

            print(f"\n处理: {airport_node} -> {airport_url}")
            urls = process_airport(driver, airport_url)

            if urls is None:
                print("  跳过（页面加载失败）")
                continue

            result_str = "\n".join(urls) if urls else ""
            if result_str:
                print(f"  订阅链接: {result_str}")
            else:
                print("  未找到订阅链接")

            ws.cell(row=row[0].row, column=3).value = result_str
            wb.save(EXCEL_PATH)

        print("\nExcel 已保存")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
