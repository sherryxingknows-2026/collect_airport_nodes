from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver.get("https://panel.meslcloud.com/")

time.sleep(10)

# cf_clearance=fSn7OtuuH3T2kI1s1_8NWquEfvndUHkZfGEPtD9qRQw-1776397876-1.2.1.1-6SFvTQalquIuppfHlnz6c4TPjY19MekKgiNbRRAtyybUXMuvSZw20SlUqKNaPimAkjAIHfL_kf_plkf2DzaEkTF0c6EVP1kv7AEWCz_z.DQSIfqWSmHAG_cZm1g_d.KR8F7S8zP5UzoMztJ0zSkgQ.hNfJ4yAtCWEuh7dgEJjOd2YArj5CkH.9JRtbdGqLe5dYK2nQ2.m.APRz6cQ6rVlUe1zPOrmK8Qk4a6VkbkZZY0WC5V5Jtrjqgj6qw5r3x5oz7HpM.WVYadPw2x7tvyBSDAlgKwx.Bel58r0S7CORgvdC24HrHUTQXhaujvyjM7XdHkGD64FqwDKzMaA5Z1Gg; crisp-client%2Fsession%2Febac6364-6a2e-4698-bb17-bbfabb609d00=session_d11bd6d2-b1ad-4678-a0ba-7eef0fb9fe45; auth_data=%7B%22site%22%3A%22MESL%22%2C%22value%22%3A%22eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpZCI6NDc4NTUsInNlc3Npb24iOiI0NjEyNDU5YTZlZGQ4MDkxZmE3NDUxMWFlODUxYTM5NyIsImlhdCI6MTc3NjczNjE4NiwiZXhwIjoxNzc3MzQwOTg2LCJwd2R2IjoiMDE4NjJkMDRkMDE2YjQ1ODgwNGNiN2ZmMTM1NzgxOTkzNGYwNWI0YmM1NzRhZDIzMzQ3YzMzZjA5NjRlOGZhNCJ9.BahKEtA6tx5iKfoo47drY8TEdd-qokZNKAkWmGlZWKQ%22%7D
cookies = [
    {
        "name": "cf_clearance",
        "value": "fSn7OtuuH3T2kI1s1_8NWquEfvndUHkZfGEPtD9qRQw-1776397876-1.2.1.1-6SFvTQalquIuppfHlnz6c4TPjY19MekKgiNbRRAtyybUXMuvSZw20SlUqKNaPimAkjAIHfL_kf_plkf2DzaEkTF0c6EVP1kv7AEWCz_z.DQSIfqWSmHAG_cZm1g_d.KR8F7S8zP5UzoMztJ0zSkgQ.hNfJ4yAtCWEuh7dgEJjOd2YArj5CkH.9JRtbdGqLe5dYK2nQ2.m.APRz6cQ6rVlUe1zPOrmK8Qk4a6VkbkZZY0WC5V5Jtrjqgj6qw5r3x5oz7HpM.WVYadPw2x7tvyBSDAlgKwx.Bel58r0S7CORgvdC24HrHUTQXhaujvyjM7XdHkGD64FqwDKzMaA5Z1Gg",
        "domain": "panel.meslcloud.com",
    },
    {
        "name": "crisp-client%2Fsession%2Febac6364-6a2e-4698-bb17-bbfabb609d00",
        "value": "session_d11bd6d2-b1ad-4678-a0ba-7eef0fb9fe45",
        "domain": "panel.meslcloud.com",
    },
    {
        "name": "auth_data",
        "value": "%7B%22site%22%3A%22MESL%22%2C%22value%22%3A%22eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpZCI6NDc4NTUsInNlc3Npb24iOiI0NjEyNDU5YTZlZGQ4MDkxZmE3NDUxMWFlODUxYTM5NyIsImlhdCI6MTc3NjczNjE4NiwiZXhwIjoxNzc3MzQwOTg2LCJwd2R2IjoiMDE4NjJkMDRkMDE2YjQ1ODgwNGNiN2ZmMTM1NzgxOTkzNGYwNWI0YmM1NzRhZDIzMzQ3YzMzZjA5NjRlOGZhNCJ9.BahKEtA6tx5iKfoo47drY8TEdd-qokZNKAkWmGlZWKQ%22%7D",
        "domain": "panel.meslcloud.com",
    },
]

for cookie in cookies:
    driver.add_cookie(cookie)

print("刷新界面")
driver.refresh()

print(driver.current_url)

time.sleep(600)

# wait = WebDriverWait(driver, 20)
# email_input = wait.until(EC.presence_of_element_located((
#         By.XPATH,
#         "//input[contains(@placeholder,'邮箱') or contains(@placeholder,'邮件') or contains(@placeholder,'email') or contains(@placeholder,'user') or contains(@placeholder,'用户')"
#         " or @type='email' or @id='email' or @name='Email']"
#     )))
# password_input = driver.find_element(
#     By.XPATH,
#     "//input[contains(@placeholder,'密码') or contains(@placeholder,'password')"
#     " or @type='password']"
# )
# email_input.clear()
# email_input.send_keys("chaxianbanmeidian@163.com")
# password_input.clear()
# password_input.send_keys("nm,./123")

# login_btn = driver.find_element(By.XPATH, "//button")
# time.sleep(2)
# login_btn.click()
# time.sleep(4)


