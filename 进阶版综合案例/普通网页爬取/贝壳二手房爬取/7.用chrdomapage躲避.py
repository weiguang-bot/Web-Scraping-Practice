import requests
from lxml import etree
from selenium import webdriver
import time
import re
import random
'''
被封杀了
'''
# --- 1. 初始化浏览器并获取“入场券” ---
bro = webdriver.Chrome()
url = 'https://qd.zu.ke.com/zufang/'
bro.get(url)
time.sleep(10)

print("请在浏览器里手动过一下验证码（如果有），或者登录。完成后在代码控制台按回车...")
input(">>> 确认完成后按回车：")

# --- 2. 同步 Selenium 的 Cookies 到 requests 会话 ---
session = requests.session()
# 这一步是核心：把浏览器的身份“偷”给发包工具
for cookie in bro.get_cookies():
    session.cookies.set(cookie['name'], cookie['value'])

# 设置跟浏览器一致的请求头
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Referer': 'https://qd.zu.ke.com/zufang/'
}

# --- 3. 开始循环发包爬取 ---
with open('贝壳租房_简单版.txt', 'a+', encoding='utf-8') as f:
    for i in range(1, 51):
        page_url = f'https://qd.zu.ke.com/zufang/pg{i}/'
        print(f"正在抓取第 {i} 页...")
        
        # 模拟 Referer 链，每一页都说是从上一页跳过来的
        if i > 1:
            headers['Referer'] = f'https://qd.zu.ke.com/zufang/pg{i-1}/'
            
        resp = session.get(page_url, headers=headers)
        
        # 检查是否拿到了数据
        if "验证码" in resp.text:
            print(f"第 {i} 页又弹验证码了！请在浏览器里点一下，点完回车我继续。")
            bro.get(page_url) # 让浏览器也跳转到这一页方便你点
            input(">>> 点完验证码按回车：")
            # 重新同步一次最新的 Cookie
            for cookie in bro.get_cookies():
                session.cookies.set(cookie['name'], cookie['value'])
            # 重新请求这一页
            resp = session.get(page_url, headers=headers)

        # --- 4. 解析数据 (用你最熟悉的逻辑) ---
        tree = etree.HTML(resp.text)
        divs = tree.xpath('//div[@class="content__list--item"]')
        
        for div in divs:
            try:
                title = div.xpath('.//p[@class="content__list--item--title"]/a/text()')[0].strip()
                price = div.xpath('string(.//span[@class="content__list--item-price"])').replace('\s','')
                # 这里可以继续加你之前的 des, time, config 逻辑
                
                f.write(f"{title}\t{price}\n")
            except:
                continue
        
        print(f"第 {i} 页抓取成功！")
        time.sleep(random.uniform(2, 5)) # 稍微歇会儿，别太快

bro.quit()