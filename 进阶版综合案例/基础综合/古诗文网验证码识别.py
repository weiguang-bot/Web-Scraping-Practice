import requests
import ddddocr
from lxml import etree
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

if __name__ == "__main__":
    # headers = {
    #     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/107.0.0.0 Safari/537.36',
    #     'cookie':'ASP.NET_SessionId=egrivfnydf0z5fsp1gdgtqu5; login=flase; Hm_lvt_9811648d1409c4608cf19093200cee83=1772778696; HMACCOUNT=D20D74BA2C09E4BD; ticketStr=206076299%7cgQEB8TwAAAAAAAAAAS5odHRwOi8vd2VpeGluLnFxLmNvbS9xLzAyODRhMVJlbGVkN2kxTlZlamhGMVkAAgR5gatpAwQAjScA; Hm_lpvt_9811648d1409c4608cf19093200cee83=1772847481; codeyz=f886cccc7ff1baca; gsw2017user=7755976%7cE63E7F496AF47526A61E1CB49947171C%7c2000%2f1%2f1%7c2000%2f1%2f1; wxopenid=defoaltid; gswZhanghao=15054097068; gswPhone=15054097068'
    # }
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/107.0.0.0 Safari/537.36',
        'cookie':'ASP.NET_SessionId=egrivfnydf0z5fsp1gdgtqu5; login=flase; Hm_lvt_9811648d1409c4608cf19093200cee83=1772778696; HMACCOUNT=D20D74BA2C09E4BD; ticketStr=206076299%7cgQEB8TwAAAAAAAAAAS5odHRwOi8vd2VpeGluLnFxLmNvbS9xLzAyODRhMVJlbGVkN2kxTlZlamhGMVkAAgR5gatpAwQAjScA; Hm_lpvt_9811648d1409c4608cf19093200cee83=1772847481; codeyz=f886cccc7ff1baca; gsw2017user=7755976%7cE63E7F496AF47526A61E1CB49947171C%7c2000%2f1%2f1%7c2000%2f1%2f1; wxopenid=defoaltid; gswZhanghao=15054097068; gswPhone=15054097068'
    }
    URL = 'https://so.gushiwen.cn/user/login.aspx?from=http://so.gushiwen.cn/user/collect.aspx'
    
    service = Service(executable_path=ChromeDriverManager().install())
    bro = webdriver.Chrome(service=service)
    
    bro.get(url=URL)
    
    # 等待页面加载
    time.sleep(2)

    #  直接截图验证码元素
    code_element = bro.find_element(By.ID, "imgCode")
    code_element.screenshot('./shiwen.png')  # 保存为png
    
    #解析验证码
    # 初始化OCR对象
    ocr = ddddocr.DdddOcr()
    # 读取图片
    with open("shiwen.png", "rb") as f:
        image = f.read()

    # 识别图片
    result = ocr.classification(image)
    print(result)  # 输出识别结果
    