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
    
    viewstate = bro.find_element(By.ID,'__VIEWSTATE').get_attribute('value')
    viewstategenerator = bro.find_element(By.ID,'__VIEWSTATEGENERATOR').get_attribute('value')
    
    #解析验证码
    # 初始化OCR对象
    ocr = ddddocr.DdddOcr()
    # 读取图片
    with open("shiwen.png", "rb") as f:
        image = f.read()

    # 识别图片
    result = ocr.classification(image)
    print(result)  # 输出识别结果
    
    '''方法一：用cookie'''
    # res = requests.get('https://www.guwendao.net/user/wode.aspx', headers=headers)
    # print(res.text) # 这就是你登录后的个人页面
    
    
    '''
    方法二：使用post请求
    一定要保持在同一个对话中，否则验证码会变
    # 使用api爬取时，一定要看这个请求的Payload ,那就是我们请求时需要带过去的东西，有时候里面带些我们不认识的东西，那可能时验证用的，就去网页中搜搜看看有没有
    '''
    # session = requests.session()
    # url = 'https://www.guwendao.net/user/login.aspx'
    # data = {
    #     '__VIEWSTATE':viewstate,
    #     '__VIEWSTATEGENERATOR':viewstategenerator,
    #     'email':'15054097068',
    #     'pwd':'XUE2001xue',
    #     'code':result,
    #     'denglu':'登录'
    # }
    # login_page_text = session.post(url=url,headers=headers,data=data).text
    # with open('gushiwen.html','w',encoding='utf-8') as f:
    #     f.write(login_page_text)
    
    
    '''方法三：用selenium'''
    email = bro.find_element(By.ID,'email')
    email.click()
    email.clear()
    email.send_keys('15054097068')
    
    time.sleep(1)
    pwd = bro.find_element(By.ID,'pwd')
    pwd.click()
    pwd.clear()
    pwd.send_keys('XUE2001xue')
    
    time.sleep(0.5)
    yanzheng = bro.find_element(By.ID,'code')
    yanzheng.click()
    yanzheng.clear()
    yanzheng.send_keys(result)
    time.sleep(1)
    denglu = bro.find_element(By.ID,'denglu')
    denglu.click()
    
    time.sleep(3)
    user_page_text = bro.page_source
    with open('gushiwenselenium','w',encoding='utf-8') as f:
        f.write(user_page_text)

    