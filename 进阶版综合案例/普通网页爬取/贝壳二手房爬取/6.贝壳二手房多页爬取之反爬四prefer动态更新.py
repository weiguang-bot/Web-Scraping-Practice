import requests
from lxml import etree
import time
import re
import random

'''需要找到二手房的
title
具体详情
配置特征
维护事时间
价格
'''

'''
问题：
容易被反爬机制给发现
法一：降低频率+增加随机延迟
被封杀了
'''

class spider:
    def __init__(self):
        self.session = requests.Session() # 使用 session 自动管理 Cookie
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9',
            'Connection': 'keep-alive',
        }
        
    def get_main_page(self):
        # 初始 Referer
        current_referer = 'https://qd.zu.ke.com/zufang/'
        
        for i in range(2, 101): # 通常从第1页开始
            url = f'https://qd.zu.ke.com/zufang/pg{i}/'
            self.headers['Referer'] = current_referer # 动态更新来源页
            
            try:
                # 增加更真实的随机延迟
                time.sleep(random.uniform(3, 7))
                
                response = self.session.get(current_referer, headers=self.headers, timeout=10)
                
                if 'CAPTCHA' in response.text or '验证' in response.text:
                    print(f"第 {i} 页触发验证码，建议更换 IP 或手动验证")
                    break
                
                tree = etree.HTML(response.text)
                divs = tree.xpath('//div[@class="content__list--item"]')
                
                if not divs:
                    print(f"第 {i} 页没有找到数据，可能已到底部或被拦截")
                    break
                
                self.parse_page(divs)
                print(f"成功爬取第 {i} 页")
                
                # 更新 Referer 为当前页，供下一页使用
                current_referer = url
                
            except Exception as e:
                print(f"第 {i} 页请求出错: {e}")
                continue

    # 提取单页信息
    def get_one_page(self,tree):
        """
        获取单页具体房间信息
        Args:
            tree (_type_): 每个的tree
        """
        # 每个信息模块
        divs = tree.xpath('//div[@class="content__list--item"]')
        with open('贝壳二手房.txt','a+',encoding='utf-8') as f:
            for div in divs:
                try:
                    #标题
                    title = div.xpath('.//p[@class="content__list--item--title"]/a/text()')
                    if not title:
                        title = title[0].strip('\n').strip(' ')
                    else:
                        title = ''
                    #详细信息
                    des_list = div.xpath('.//p[@class="content__list--item--des"]/text()')
                    #
                    des_list = [re.sub(r'[\n\s-]+', '', s) for s in des_list if re.sub(r'[\n\s-]+', '', s)]
                    des = ' '.join(des_list)
                    # 配置if re.sub(r'[\n\s-]+', '', s)是为了过滤清理后会变成空字符串 '' 的元素
                    config_list = []
                    i_list = div.xpath('.//p[@class="content__list--item--bottom oneline"]/i')
                    for i in i_list:
                        config_list.append(i.xpath("./text()")[0].strip('\n').strip(' ') if i.xpath("./text()") else '') 
                    config = ' '.join(config_list)
                    # 维护时间
                    time = div.xpath('.//p[@class="content__list--item--brand oneline"]/span[@class="content__list--item--time oneline"]/text()')[0]
                    # 价钱
                    space = div.xpath('string(.//span[@class="content__list--item-price"])')
                    space = re.sub('\s','',space)
                    print(title,des,config,time,space)
                    f.write("标题："+title +'\t'+"详细信息："+des+'\t'+"配置信息："+des+'\t'+'维护时间：'+time+'\t'+"价钱:"+space+'\n')
                except Exception as e:
                    print(e)
                    
        print("贝壳二手房单页信息爬取成功")
        
if __name__ == "__main__":
    sp = spider()
    sp.get_main_page()




    