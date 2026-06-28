import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver import ChromeOptions
from time import sleep

option = ChromeOptions()
option.add_experimental_option('excludeSwitches', ['enable-logging'])
option.add_experimental_option("excludeSwitches", ['enable-automation'])
option.add_argument("--no-sandbox")
option.add_argument("--disable-dev-shm-usage")
option.add_argument("--window-size=1920,1080")  # 建议设置窗口大小

service = Service(executable_path=ChromeDriverManager().install())
bro = webdriver.Chrome(service=service,options=option)

if __name__ == "__main__":
    bro.get('https://useragentstring.com/pages/useragentstring.php?name=Chrome')
    sleep(3)
    bro.quit()