'''
思路：
这个没有什么js逆向加密，只不过是params中的时间是动态的
'''


import requests
import time
class Spider(object):
    def __init__(self):
        self.headers = headers = {
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'Accept-Language': 'zh-CN,zh;q=0.9',
            'Cache-Control': 'no-cache',
            'Connection': 'keep-alive',
            'Pragma': 'no-cache',
            'Referer': 'https://www.sogou.com/web?query=%E4%B8%AD%E5%9B%BD&_asf=www.sogou.com&_ast=&w=01019900&p=40040100&ie=utf8&from=index-nologin&s_from=sugg&sourceid=9_01_08&sessiontime=1773225331123',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'same-origin',
            'Sec-Fetch-User': '?1',
            'Upgrade-Insecure-Requests': '1',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36',
            'sec-ch-ua': '"Not:A-Brand";v="99", "Google Chrome";v="145", "Chromium";v="145"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'Cookie': 'IPLOC=CN2301; SUID=2A70376FDB53A20B00000000693667AF; cuid=AAHj8yKzVwAAAAuiVJfoQQAASQU=; SUV=1765173169175992; zs_tab_tip_exp=1; usid=5470376F4451A20B0000000069420677; ABTEST=5|1773224725|v17; SNUID=C4AAEDB4DBDC9767D7055DF2DB6A9AB6; LSTMV=835%2C47; LCLKINT=3710',
        }
        self.url = 'https://www.sogou.com/web'
    
    def get_first_html(self):
        """
        发起请求，获取数据
        """
        timeStamp = int(time.time() * 1000)
        params = {
            'query': '中国',
            '_ast': '1773225332',
            '_asf': 'www.sogou.com',
            'w': '01029901',
            'p': '40040100',
            'dp': '1',
            'cid': '',
            's_from': 'result_up',
            'sourceid': '5_01_03',
            'sessiontime': f'{timeStamp}',
        }
        response= requests.get(url=self.url,params=params,headers=self.headers).text
        with open('搜狐.txt','w+',encoding='utf-8') as f:
            f.write(response)
        print('首页数据保存成功')
        print(response)
        
        #保存其他页数据
        self.get_other_html(params=params)
    
    def get_other_html(self,params):
        input_num = input('请输入搜索多少页内容')
        params['autopage'] = 1
        params['ajax']  = 1
        for i in range(2,int(input_num)):
            time.sleep(1)
            params['page'] = i
            response= requests.get(url=self.url,params=params,headers=self.headers).text
            with open('搜狐.txt','a+',encoding='utf-8') as f:
                f.write(response)
            print('其他页数据保存成功')
            # print(response)
                
if __name__ == "__main__":
    s = Spider()
    s.get_first_html()