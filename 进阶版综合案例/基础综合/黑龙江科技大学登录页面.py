'''
考点：（关键）
# 1. Selenium浏览器有自己的会话
bro.get(url)  
# bro内部有自己的cookies存储，通过 bro.get_cookies() 可以获取

# 2. requests.session() 也有自己的会话
session = requests.session()
# session内部也有自己的cookies存储，通过 session.cookies 可以获取

# 3. 它们是独立的，不会自动同步！
# 必须手动把 bro 的cookies复制到 session 中
for cookie in bro.get_cookies():
    session.cookies.set(cookie['name'], cookie['value'])

'''
import requests
from lxml import etree
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time
import ddddocr

#注意点一：不要自己设置cookies，要保持同一个会话中，因此提取selenium的cookies

headers = {
    'Accept': 'application/json, text/javascript, */*; q=0.01',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
    'Origin': 'https://yjsjw.usth.edu.cn:9003',
    'Pragma': 'no-cache',
    'Referer': 'https://yjsjw.usth.edu.cn:9003/auth/login',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    # 'Cookie': 'route=a8500f9ff31ef25dab2560ed279796ad; SESSION=OGM1NTU5ZDAtMDMxZi00MDNiLWE5MDQtZjExODI2MWJkYjJh',
}



URL = 'https://yjsjw.usth.edu.cn:9003/auth/login'

service = Service(executable_path=ChromeDriverManager().install())
bro = webdriver.Chrome(service=service)

bro.get(url=URL)
# 等待页面加载
time.sleep(2)
#  直接截图验证码元素
code_element = bro.find_element(By.ID, "captcha")
code_element.screenshot('./shiwen.png')  # 保存为png

orc = ddddocr.DdddOcr()
with open("shiwen.png",'rb') as f:
    image = f.read()

  # 识别图片
result = orc.classification(image)
print(result)  # 输出识别结果

#设置同一个对话
session = requests.session()
selenium_cookies = bro.get_cookies()

#设置同意对话的cookies
for cookie in selenium_cookies:
    session.cookies.set(cookie['name'], cookie['value'])
    
data = {
    'username': '2025200431',
    'password': 'a737b1fb616904df31aaad03827fd60f10511da4478ee41e7710c241685a2351',
    'captcha': f'{result}',
}


response = session.post('https://yjsjw.usth.edu.cn:9003/auth/login/check', headers=headers, data=data)
print(response.text)

