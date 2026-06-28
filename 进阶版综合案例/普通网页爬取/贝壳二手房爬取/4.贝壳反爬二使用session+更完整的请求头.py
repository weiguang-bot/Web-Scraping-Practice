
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
法二：使用session+完整的请求头
被封杀了
'''

class spider:
    def __init__(self):
        self.session = requests.Session()  # 使用 Session 保持连接
        self.session.headers.update({
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9',
            'Cache-Control': 'no-cache',
            'Connection': 'keep-alive',
            'Pragma': 'no-cache',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'same-site',
            'Sec-Fetch-User': '?1',
            'Upgrade-Insecure-Requests': '1',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        })
        # cookies 也加到 session 里
        self.cookies = {
    'lianjia_uuid': '314bca8d-01dd-4ab9-ab31-856dba78fe73',
    'sensorsdata2015jssdkcross': '%7B%22distinct_id%22%3A%2219aed4b3049657-02942730da4eb2-26061b51-1024000-19aed4b304a1458%22%2C%22%24device_id%22%3A%2219aed4b3049657-02942730da4eb2-26061b51-1024000-19aed4b304a1458%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E8%87%AA%E7%84%B6%E6%90%9C%E7%B4%A2%E6%B5%81%E9%87%8F%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fwww.google.com.hk%2F%22%2C%22%24latest_referrer_host%22%3A%22www.google.com.hk%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%7D%7D',
    'crosSdkDT2019DeviceId': '7w7yra--1vlpj0-qgl9t7k5pqt5jiw-cvfo19hvv',
    'Hm_lvt_b160d5571570fd63c347b9d4ab5ca610': '1774957319',
    'HMACCOUNT': 'D20D74BA2C09E4BD',
    'digv_extends': '%7B%22utmTrackId%22%3A%22%22%7D',
    'ke_uuid': 'e6d826ab283267407be2190bf094a451',
    '_ga': 'GA1.2.449874503.1774958011',
    'login_ucid': '2000000531800060',
    'lianjia_token': '2.00135fae9249765c8202f287a31074bb31',
    'lianjia_token_secure': '2.00135fae9249765c8202f287a31074bb31',
    'security_ticket': 'HcJLEYrvYi8nNLvUrSMRzyWeTXhFU1a+qViBgR3lHfz9UoT679pl1E1w6w+gqezQamndtPvV+Gd9crxj9vYH8l5DcEoDWyPfM04cos0W1s9o7Yio9PjWYncvVvEiKQ0FIW72ENbJKA5X93E9sSkJBttNEbooaXBo+zBKeyXqJRY=',
    'ftkrc_': 'fa60447b-1654-4e6f-b47f-f84917727b6b',
    'lfrc_': 'ee94e9a7-06e3-4a1f-88ce-8466cbf93186',
    'select_city': '370200',
    'lianjia_ssid': 'd767ecfb-5dc5-4e11-a280-f6086be3d902',
    'hip': '2B-tF4ZbNwbAkK29d9-3xTFAyLrB4xHCQpJ2XbEl9NC0phRi2XK0BMDjdtq7DeGv4DsCpE8aNeGrkOsVJc39-H6I6mHtX8awBDafpScvoDtvst5G2KhkqrT5fGNTUmNJuh0CnLhmsj_e7Gn4eEk4q2smOwbiMnj4UiQLX1KEG6GIMGQAVfwl16s_64lqkk28aOgQtcgD1mwR2uf18dgHreeEN8Tg1IIyBqE_egFa-rXXBOJ0ANSiicr5Da08tdIFWnQ0GuIeqmAFYmShZulDyMwghVOvKcRJXMBsU6YPFGTOrzFWf3fZDpSNiuN9A_n1FcyLDRmioZolH4RgQsnrJxYN24WWitaMqwjolUVTiR5ZAdey2v7B-rqYO8YTElQm2ceuZXAQWznERIJ8bkkZvoJO6Q%3D%3D',
    'Hm_lpvt_b160d5571570fd63c347b9d4ab5ca610': '1775135719',
    'srcid': 'eyJ0Ijoie1wiZGF0YVwiOlwiNzIwOTBkMjZhM2VjOWY0NTdhNWI0NjEwZTY3MTRlMGI4NTE4YjQ4NzUxODAxZWY3YzNhMGI2NDIxMWJkZDAwZmRkOWM0NjYzNmYyMTBiZTRjN2JlZWJkMTYyNWFhNzY2NTg3Yjg1NzNmNTNjZDI0OTI4OGFmYTg3ODdlNzllZjQ3NzY1YmUzZWI1ZDlmNzhkZmUyNGQ2MjgyODZiOGU0MGUyYTM4Y2RlNGU3NTZkNGVmNDRhOGE4MWJkYmI0YmYwNDZlYWY5ZGVkMTc3M2NhOGZkZDY1ZDBjMDRjZjA2ZTYyMzVjYTYxMjdjNWMwNjdiM2IyYzZkNDAxMzVlNzg3MFwiLFwia2V5X2lkXCI6XCIxXCIsXCJzaWduXCI6XCI1MDJmZDYxMVwifSIsInIiOiJodHRwczovL3FkLmtlLmNvbS9lcnNob3VmYW5nL3BnMTAwLyIsIm9zIjoid2ViIiwidiI6IjAuMSJ9',
}
        self.session.cookies.update(self.cookies)
        
    def get_main_page(self):
        for i in range(1,101):
            time.sleep(2)
            url = f'https://qd.zu.ke.com/zufang/pg{i}/#contentList'
            response = self.session.get(url=url)
            # 检查是否被拦截
            if 'CAPTCHA' in response.text or '验证' in response.text:
                print(f"第 {i} 页触发验证码，停止爬取")
                break
            tree = etree.HTML(response.text)
            self.get_one_page(tree)
            print(f"正在爬取第{i}页数据")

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
                    title = div.xpath('.//p[@class="content__list--item--title"]/a/text()')[0].strip('\n').strip(' ')
                    #详细信息
                    des_list = div.xpath('.//p[@class="content__list--item--des"]/text()')
                    #
                    des_list = [re.sub(r'[\n\s-]+', '', s) for s in des_list if re.sub(r'[\n\s-]+', '', s)]
                    des = ' '.join(des_list)
                    # 配置if re.sub(r'[\n\s-]+', '', s)是为了过滤清理后会变成空字符串 '' 的元素
                    config_list = []
                    i_list = div.xpath('.//p[@class="content__list--item--bottom oneline"]/i')
                    for i in i_list:
                        config_list.append(i.xpath("./text()")[0].strip('\n').strip(' ')) 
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