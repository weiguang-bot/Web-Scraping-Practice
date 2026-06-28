'''
因为前几次都是被封杀掉，因此做一个纯机器的chromapage
有一个简单的办法：直接用代理
顺便练习一下chromapage
'''

'''
思路：
先初始化chromapage，让其附带上浏览器登录之后的cokkeis
然后分页获取信息
如果遇到人机验证的时候，需要用户自己去验证，验证完成后，需要在终端输入yes，才可继续
如果没有出现验证，到达100页的时候也会停止
否则就一直继续

'''



import requests
from DrissionPage import ChromiumPage,ChromiumOptions
import os
from time import sleep
import re
import random

class Spider(object):
    def __init__(self):
        # 找不到信息就等1s
        self.chroma = ChromiumPage(timeout=1)
        self.cookie_str = "lianjia_uuid=314bca8d-01dd-4ab9-ab31-856dba78fe73; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%2219aed4b3049657-02942730da4eb2-26061b51-1024000-19aed4b304a1458%22%2C%22%24device_id%22%3A%2219aed4b3049657-02942730da4eb2-26061b51-1024000-19aed4b304a1458%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E8%87%AA%E7%84%B6%E6%90%9C%E7%B4%A2%E6%B5%81%E9%87%8F%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fwww.google.com.hk%2F%22%2C%22%24latest_referrer_host%22%3A%22www.google.com.hk%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%7D%7D; crosSdkDT2019DeviceId=7w7yra--1vlpj0-qgl9t7k5pqt5jiw-cvfo19hvv; ke_uuid=e6d826ab283267407be2190bf094a451; _ga=GA1.2.449874503.1774958011; ftkrc_=fa60447b-1654-4e6f-b47f-f84917727b6b; lfrc_=ee94e9a7-06e3-4a1f-88ce-8466cbf93186; Hm_lvt_b160d5571570fd63c347b9d4ab5ca610=1774957319,1775206255; HMACCOUNT=D20D74BA2C09E4BD; select_city=370200; GUARANTEE_POPUP_SHOW=true; GUARANTEE_BANNER_SHOW=true; login_ucid=2000000531800060; lianjia_token=2.00151baf5f4f325d4f04b6866e975411c2; lianjia_token_secure=2.00151baf5f4f325d4f04b6866e975411c2; security_ticket=pWPPsDTNY/P9ddg+XzPTnoGoe01un116zh40vzkh/5olpuyl9/TqwgoOrAWhcEp7reIIsr8dhPGFyEan8PRGGNR3020xOWXboxkgilNgF44wxNRZ+8/iJ+no8ZmTG6ZRelKPl6fz/OplIivLY8jKsC0oiTgcIsIJWpWr6FlypjI=; Hm_lpvt_b160d5571570fd63c347b9d4ab5ca610=1775206415; srcid=eyJ0Ijoie1wiZGF0YVwiOlwiNzIwOTBkMjZhM2VjOWY0NTdhNWI0NjEwZTY3MTRlMGI4NTE4YjQ4NzUxODAxZWY3YzNhMGI2NDIxMWJkZDAwZjg4MWY3NTY1YTEyYjQzODBkNjI2YmU3MDJmOWJiYzAxY2YxOTA0OTY0NGY4YmUwODlhOGM4YWE0MzNmOTU3ODRkZGM4OTM5Y2Y4OWZmNWFhNDczMjViMWNjMTE3YTNlMzcwNmQ0ZWFkNTZkMWY4ZmQ0NTFmOTUyZDgwZmVlYjE1MDI5ZGJjNWU4MDFmOGY4YzIyOTA1NzM1YzBlMWZmNTgxYmRlNzkyMDI3OGNkMTRjNDdkZjc3M2JhZDE1YzkxY1wiLFwia2V5X2lkXCI6XCIxXCIsXCJzaWduXCI6XCJmNjZhNmZlZVwifSIsInIiOiJodHRwczovL3FkLnp1LmtlLmNvbS96dWZhbmcvcGczLyNjb250ZW50TGlzdCIsIm9zIjoid2ViIiwidiI6IjAuMSJ9; lianjia_ssid=d880fb7d-3c34-4d49-82e2-23c4e060ac35; hip=PMqTkQcEuNBWtARpWnY4peHMw5WUgNOD_FFZmGr4LGczJRlevm75945veV766yo8eYJmmbPDOG9mJ_w54SwVyPKB1g2ef5bSbHUM-ePcOaLQ-vfzfnCioyxFACL1DIsoLJpHzRUEVtwu5WllY-lKqq_BTFjQe8skdO6JCtULbF2GNOF1DBkVbVk3vlRV-N5smjpJyqn3j9CqzTcZF40FQ1c5A9tUWlEr-LY-k6UfuQH2gKh88_c4Q10mjvidBG6yJ8IxeYTFcaawNyRwAfjsup0faMO-MJCRRTg%3D"
        
    
    #初始化chroma浏览器,装填cookies
    def init_chroma(self):
        self.chroma.get('https://qd.zu.ke.com')
        sleep(1)
        self.chroma.set.cookies(self.cookie_str)
        
    # 爬取多页的
    def get_main_page(self):
        self.chroma.get('https://qd.zu.ke.com/zufang/pg1/#contentList')
        sleep(2)
        while True:
            # 随机延迟 4-8 秒，模拟人类行为
            delay = random.uniform(5, 10)
            sleep(delay)
            # 每个信息模块
            divs = self.chroma.eles('xpath://div[@class="content__list--item"]')
            self.get_one_page_content(divs)
            next = self.chroma.ele('xpath://div[@class="content__pg"]/a[@class="next"]')
            # 如果出现人机验证
            if self.chroma.ele('text:人机验证'):
                self.preocess_robot()
            # 到最后一页退出
            elif not next:
                break
            # 有next的情况
            else:
                next.click()
                

    # 处理人机验证
    def preocess_robot(self,cl_bottom):
        try:
            cl_bottom = self.chroma.ele('text:点击按钮开始验证')
            cl_bottom.click()
        except Exception as e:
            print(e)
        tag = input("等待用户进行验证，如果验证完毕请输入yes：")
        while tag != 'yes':
            tag = input("等待用户进行验证，如果验证完毕请输入yes：")
        
    
    # 获得单页信息的                
    def get_one_page_content(self,divs):
        count = 0
        with open('贝壳二手房.txt','a+',encoding='utf-8') as f:
            for div in divs:
                count+=1
                try:
                    #标题
                    title = div.ele('xpath:.//p[@class="content__list--item--title"]/a').text
                    #详细信息
                    des_str = div.ele('xpath:.//p[@class="content__list--item--des"]').text
                    des = re.sub(r'[\n\s-]+', '', des_str)
                    # 配置if re.sub(r'[\n\s-]+', '', s)是为了过滤清理后会变成空字符串 '' 的元素
                    config_list = []
                    i_list = div.eles('xpath:.//p[@class="content__list--item--bottom oneline"]/i')
                    for i in i_list:
                        config_list.append(i.text.strip('\n').strip(' ')) 
                    config = ' '.join(config_list)
                    # 维护时间
                    time = div.ele('xpath:.//p[@class="content__list--item--brand oneline"]/span[@class="content__list--item--time oneline"]').text
                    # 价钱
                    space = div.ele('xpath:.//span[@class="content__list--item-price"]').text
                    space = re.sub('\s','',space)
                    #页数
                    page_num = self.chroma.ele('xpath://class="content__pg"').attr('data-curpage')
                    print(title,des,config,time,space)
                    f.write("标题："+title +'\t'+"详细信息："+des+'\t'+"配置信息："+des+'\t'+'维护时间：'+time+'\t'+"价钱:"+space+'\n')
                except Exception as e:
                    print(e)
        print(f"{page_num}页共{count}条数据\n")

if __name__ == "__main__":
    s = Spider()
    s.init_chroma()
    s.get_main_page()
        