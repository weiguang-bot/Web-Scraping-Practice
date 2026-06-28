import requests
from lxml import etree
import time
import re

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
法三：使用代理
被封杀了
'''


class spider:
    def __init__(self):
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
        'Hm_lpvt_b160d5571570fd63c347b9d4ab5ca610': '1775099417',
        'GUARANTEE_POPUP_SHOW': 'true',
        'GUARANTEE_BANNER_SHOW': 'true',
        'lianjia_ssid': 'd767ecfb-5dc5-4e11-a280-f6086be3d902',
        'hip': 'CrQWYwA91ghuVjWy5rP3FT8AOmWXzqiDz66vrM5-e800VBbPY13U58n5zKuTQxMmf5Oe1HBp9lhlljgZ02hQwJsDDBeMp6jqcrqDW6Ksz4cyjk938QHDGCutzxkCoSxkOh2j1HoSGRWRgXJDnTsy27lNglISFfQcF0sspmkEHc8o3TnlkSBtHtTf_PaO8PakSoqdtEGEdsOpq26sNuf0clBfXwrANDuTaZHrkjXNCYLUlkNu-Cq-gcbKJh9OzerOTk0AGoDbmEsABNi1210_BBRAo27GgSdhphAu8743r3SqwH0%3D',
        'srcid': 'eyJ0Ijoie1wiZGF0YVwiOlwiNzIwOTBkMjZhM2VjOWY0NTdhNWI0NjEwZTY3MTRlMGI4NTE4YjQ4NzUxODAxZWY3YzNhMGI2NDIxMWJkZDAwZmRkOWM0NjYzNmYyMTBiZTRjN2JlZWJkMTYyNWFhNzY2NTg3Yjg1NzNmNTNjZDI0OTI4OGFmYTg3ODdlNzllZjQ3NzY1YmUzZWI1ZDlmNzhkZmUyNGQ2MjgyODZiOGU0MDI0ZWFjZDMwMzJlNTY3NWM1MmJmODdjZmEwNTlkMGI2NGU4MGNkYjg1YWVkYjVjZmRkNDk0ODIxMjU5MGIwYTkyMzgzYzljZTEyNjY5ZDQ4ODA1NDNhNDJmNWFmNmQzN1wiLFwia2V5X2lkXCI6XCIxXCIsXCJzaWduXCI6XCI4ZDUyZDk4M1wifSIsInIiOiJodHRwczovL3FkLnp1LmtlLmNvbS96dWZhbmcvcGc1LyNjb250ZW50TGlzdCIsIm9zIjoid2ViIiwidiI6IjAuMSJ9',
    }

        self.headers = {
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Language': 'zh-CN,zh;q=0.9',
        'Cache-Control': 'no-cache',
        'Connection': 'keep-alive',
        'Pragma': 'no-cache',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
        'Upgrade-Insecure-Requests': '1',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
        'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        # 'Cookie': 'lianjia_uuid=314bca8d-01dd-4ab9-ab31-856dba78fe73; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%2219aed4b3049657-02942730da4eb2-26061b51-1024000-19aed4b304a1458%22%2C%22%24device_id%22%3A%2219aed4b3049657-02942730da4eb2-26061b51-1024000-19aed4b304a1458%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E8%87%AA%E7%84%B6%E6%90%9C%E7%B4%A2%E6%B5%81%E9%87%8F%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fwww.google.com.hk%2F%22%2C%22%24latest_referrer_host%22%3A%22www.google.com.hk%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%7D%7D; crosSdkDT2019DeviceId=7w7yra--1vlpj0-qgl9t7k5pqt5jiw-cvfo19hvv; Hm_lvt_b160d5571570fd63c347b9d4ab5ca610=1774957319; HMACCOUNT=D20D74BA2C09E4BD; digv_extends=%7B%22utmTrackId%22%3A%22%22%7D; ke_uuid=e6d826ab283267407be2190bf094a451; _ga=GA1.2.449874503.1774958011; login_ucid=2000000531800060; lianjia_token=2.00135fae9249765c8202f287a31074bb31; lianjia_token_secure=2.00135fae9249765c8202f287a31074bb31; security_ticket=HcJLEYrvYi8nNLvUrSMRzyWeTXhFU1a+qViBgR3lHfz9UoT679pl1E1w6w+gqezQamndtPvV+Gd9crxj9vYH8l5DcEoDWyPfM04cos0W1s9o7Yio9PjWYncvVvEiKQ0FIW72ENbJKA5X93E9sSkJBttNEbooaXBo+zBKeyXqJRY=; ftkrc_=fa60447b-1654-4e6f-b47f-f84917727b6b; lfrc_=ee94e9a7-06e3-4a1f-88ce-8466cbf93186; select_city=370200; Hm_lpvt_b160d5571570fd63c347b9d4ab5ca610=1775099417; GUARANTEE_POPUP_SHOW=true; GUARANTEE_BANNER_SHOW=true; lianjia_ssid=d767ecfb-5dc5-4e11-a280-f6086be3d902; hip=CrQWYwA91ghuVjWy5rP3FT8AOmWXzqiDz66vrM5-e800VBbPY13U58n5zKuTQxMmf5Oe1HBp9lhlljgZ02hQwJsDDBeMp6jqcrqDW6Ksz4cyjk938QHDGCutzxkCoSxkOh2j1HoSGRWRgXJDnTsy27lNglISFfQcF0sspmkEHc8o3TnlkSBtHtTf_PaO8PakSoqdtEGEdsOpq26sNuf0clBfXwrANDuTaZHrkjXNCYLUlkNu-Cq-gcbKJh9OzerOTk0AGoDbmEsABNi1210_BBRAo27GgSdhphAu8743r3SqwH0%3D; srcid=eyJ0Ijoie1wiZGF0YVwiOlwiNzIwOTBkMjZhM2VjOWY0NTdhNWI0NjEwZTY3MTRlMGI4NTE4YjQ4NzUxODAxZWY3YzNhMGI2NDIxMWJkZDAwZmRkOWM0NjYzNmYyMTBiZTRjN2JlZWJkMTYyNWFhNzY2NTg3Yjg1NzNmNTNjZDI0OTI4OGFmYTg3ODdlNzllZjQ3NzY1YmUzZWI1ZDlmNzhkZmUyNGQ2MjgyODZiOGU0MDI0ZWFjZDMwMzJlNTY3NWM1MmJmODdjZmEwNTlkMGI2NGU4MGNkYjg1YWVkYjVjZmRkNDk0ODIxMjU5MGIwYTkyMzgzYzljZTEyNjY5ZDQ4ODA1NDNhNDJmNWFmNmQzN1wiLFwia2V5X2lkXCI6XCIxXCIsXCJzaWduXCI6XCI4ZDUyZDk4M1wifSIsInIiOiJodHRwczovL3FkLnp1LmtlLmNvbS96dWZhbmcvcGc1LyNjb250ZW50TGlzdCIsIm9zIjoid2ViIiwidiI6IjAuMSJ9',
    }

        self.proxies = {
            'http': 'http://139.196.175.68:8888'
        }
    def get_main_page(self):
        for i in range(1,101):
            time.sleep(2)
            url = f'https://qd.zu.ke.com/zufang/pg{i}/#contentList'
            response = requests.get(url=url, cookies=self.cookies, headers=self.headers,proxies=self.proxies)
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




    