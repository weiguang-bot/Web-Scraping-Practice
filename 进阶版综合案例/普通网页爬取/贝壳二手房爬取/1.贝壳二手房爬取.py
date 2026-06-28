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

cookies = {
    'lianjia_uuid': '314bca8d-01dd-4ab9-ab31-856dba78fe73',
    'sensorsdata2015jssdkcross': '%7B%22distinct_id%22%3A%2219aed4b3049657-02942730da4eb2-26061b51-1024000-19aed4b304a1458%22%2C%22%24device_id%22%3A%2219aed4b3049657-02942730da4eb2-26061b51-1024000-19aed4b304a1458%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E8%87%AA%E7%84%B6%E6%90%9C%E7%B4%A2%E6%B5%81%E9%87%8F%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fwww.google.com.hk%2F%22%2C%22%24latest_referrer_host%22%3A%22www.google.com.hk%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%7D%7D',
    'crosSdkDT2019DeviceId': '7w7yra--1vlpj0-qgl9t7k5pqt5jiw-cvfo19hvv',
    'Hm_lvt_b160d5571570fd63c347b9d4ab5ca610': '1774957319',
    'HMACCOUNT': 'D20D74BA2C09E4BD',
    'digv_extends': '%7B%22utmTrackId%22%3A%22%22%7D',
    'ke_uuid': 'e6d826ab283267407be2190bf094a451',
    '_ga': 'GA1.2.449874503.1774958011',
    'hip': 'Wh8tI-DfDPfCL4x0Sgsio26YfYP_QXLfGPehfka501nhcU84LReQazG950dN9F6f-W0hRC8Wt-JZBIFDr7SKmDdm_XWuFQ0qlkajHDqAihRXbIG-qteCkwbqwg23KeyZdbD4V5XYOxv_r_18T_1-63s6p1EERZfA5W8GAt6cK714i0izL_BMaRRT2pOyu9yooNN-bQBgBhcsSAjF5TOLlzXaf4nprKwD5YxKPJdB7Lyfg2gnxuUQIjhbKdXGM89dlwxVOGmdGIHM6wI8rZzqNnI8pXG6I1ZLooFEp_amqKEneytVhh9hIc-zhTDLtP6dWxyYt8SErseJLg%3D%3D',
    'login_ucid': '2000000531800060',
    'lianjia_token': '2.00135fae9249765c8202f287a31074bb31',
    'lianjia_token_secure': '2.00135fae9249765c8202f287a31074bb31',
    'security_ticket': 'HcJLEYrvYi8nNLvUrSMRzyWeTXhFU1a+qViBgR3lHfz9UoT679pl1E1w6w+gqezQamndtPvV+Gd9crxj9vYH8l5DcEoDWyPfM04cos0W1s9o7Yio9PjWYncvVvEiKQ0FIW72ENbJKA5X93E9sSkJBttNEbooaXBo+zBKeyXqJRY=',
    'ftkrc_': 'fa60447b-1654-4e6f-b47f-f84917727b6b',
    'lfrc_': 'ee94e9a7-06e3-4a1f-88ce-8466cbf93186',
    'lianjia_ssid': 'e5789a80-1f5e-4763-bacd-0a99f02d8b2f',
    'select_city': '370200',
    'Hm_lpvt_b160d5571570fd63c347b9d4ab5ca610': '1775099417',
    'GUARANTEE_POPUP_SHOW': 'true',
    'srcid': 'eyJ0Ijoie1wiZGF0YVwiOlwiOTcyZTc1M2Q4OWVhM2ZkNGI3MDNiYTk2MTU1Y2Q2MmRlZDgzMTA2M2ZjNjM1ZjM4OGVjZDQ2NzI2NjEyNjNkYmRiYzFiYzkwNGQ4MzFlNDlkZDQzNDdjY2Q2YTQ1ODlkZjhmODY5ODU2MzFlY2UwZGYxZjE1MjZjYTM3YWYyNWE4YjNmOTRkMGI3NTI2ZDkwOWEwZWZiZDI0MWRhNjkyNTc4YTBjMDA1OTBhNGU2OGMwM2I5OTVkZmJmNWYzNmY1YzNjMzkyYmI5NzQxYjk0MWNlYWMzMTNmNDUxMGU3ZmRkMmMzODk4NjMzZmRhNzg2NmY0NTA4NzZmZTg2OTFjYVwiLFwia2V5X2lkXCI6XCIxXCIsXCJzaWduXCI6XCIxMTM2OTI0ZFwifSIsInIiOiJodHRwczovL3FkLnp1LmtlLmNvbS96dWZhbmciLCJvcyI6IndlYiIsInYiOiIwLjEifQ==',
    'GUARANTEE_BANNER_SHOW': 'true',
}

headers = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Pragma': 'no-cache',
    'Referer': 'https://qd.ke.com/',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'same-site',
    'Sec-Fetch-User': '?1',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    # 'Cookie': 'lianjia_uuid=314bca8d-01dd-4ab9-ab31-856dba78fe73; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%2219aed4b3049657-02942730da4eb2-26061b51-1024000-19aed4b304a1458%22%2C%22%24device_id%22%3A%2219aed4b3049657-02942730da4eb2-26061b51-1024000-19aed4b304a1458%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E8%87%AA%E7%84%B6%E6%90%9C%E7%B4%A2%E6%B5%81%E9%87%8F%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fwww.google.com.hk%2F%22%2C%22%24latest_referrer_host%22%3A%22www.google.com.hk%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%7D%7D; crosSdkDT2019DeviceId=7w7yra--1vlpj0-qgl9t7k5pqt5jiw-cvfo19hvv; Hm_lvt_b160d5571570fd63c347b9d4ab5ca610=1774957319; HMACCOUNT=D20D74BA2C09E4BD; digv_extends=%7B%22utmTrackId%22%3A%22%22%7D; ke_uuid=e6d826ab283267407be2190bf094a451; _ga=GA1.2.449874503.1774958011; hip=Wh8tI-DfDPfCL4x0Sgsio26YfYP_QXLfGPehfka501nhcU84LReQazG950dN9F6f-W0hRC8Wt-JZBIFDr7SKmDdm_XWuFQ0qlkajHDqAihRXbIG-qteCkwbqwg23KeyZdbD4V5XYOxv_r_18T_1-63s6p1EERZfA5W8GAt6cK714i0izL_BMaRRT2pOyu9yooNN-bQBgBhcsSAjF5TOLlzXaf4nprKwD5YxKPJdB7Lyfg2gnxuUQIjhbKdXGM89dlwxVOGmdGIHM6wI8rZzqNnI8pXG6I1ZLooFEp_amqKEneytVhh9hIc-zhTDLtP6dWxyYt8SErseJLg%3D%3D; login_ucid=2000000531800060; lianjia_token=2.00135fae9249765c8202f287a31074bb31; lianjia_token_secure=2.00135fae9249765c8202f287a31074bb31; security_ticket=HcJLEYrvYi8nNLvUrSMRzyWeTXhFU1a+qViBgR3lHfz9UoT679pl1E1w6w+gqezQamndtPvV+Gd9crxj9vYH8l5DcEoDWyPfM04cos0W1s9o7Yio9PjWYncvVvEiKQ0FIW72ENbJKA5X93E9sSkJBttNEbooaXBo+zBKeyXqJRY=; ftkrc_=fa60447b-1654-4e6f-b47f-f84917727b6b; lfrc_=ee94e9a7-06e3-4a1f-88ce-8466cbf93186; lianjia_ssid=e5789a80-1f5e-4763-bacd-0a99f02d8b2f; select_city=370200; Hm_lpvt_b160d5571570fd63c347b9d4ab5ca610=1775099417; GUARANTEE_POPUP_SHOW=true; srcid=eyJ0Ijoie1wiZGF0YVwiOlwiOTcyZTc1M2Q4OWVhM2ZkNGI3MDNiYTk2MTU1Y2Q2MmRlZDgzMTA2M2ZjNjM1ZjM4OGVjZDQ2NzI2NjEyNjNkYmRiYzFiYzkwNGQ4MzFlNDlkZDQzNDdjY2Q2YTQ1ODlkZjhmODY5ODU2MzFlY2UwZGYxZjE1MjZjYTM3YWYyNWE4YjNmOTRkMGI3NTI2ZDkwOWEwZWZiZDI0MWRhNjkyNTc4YTBjMDA1OTBhNGU2OGMwM2I5OTVkZmJmNWYzNmY1YzNjMzkyYmI5NzQxYjk0MWNlYWMzMTNmNDUxMGU3ZmRkMmMzODk4NjMzZmRhNzg2NmY0NTA4NzZmZTg2OTFjYVwiLFwia2V5X2lkXCI6XCIxXCIsXCJzaWduXCI6XCIxMTM2OTI0ZFwifSIsInIiOiJodHRwczovL3FkLnp1LmtlLmNvbS96dWZhbmciLCJvcyI6IndlYiIsInYiOiIwLjEifQ==; GUARANTEE_BANNER_SHOW=true',
}

response = requests.get('https://qd.zu.ke.com/zufang', cookies=cookies, headers=headers)

tree = etree.HTML(response.text)

# 每个信息模块
divs = tree.xpath('//div[@class="content__list--item"]')
with open('贝壳二手房.txt','w+',encoding='utf-8') as f:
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
    
    



    