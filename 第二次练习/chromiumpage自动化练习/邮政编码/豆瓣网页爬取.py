import requests
from DrissionPage import ChromiumPage,ChromiumOptions
import os
from time import sleep

class Spider(object):
    
    # os.system('taskkill /im chrome.exe /f') # 强制关闭所有 Chrome 进程
    sleep(1)
    def __init__(self):
        # 先实例化配置对象
        # self.co = ChromiumOptions()
        # self.co.set_user_data_path(r'C:\Users\Administrator\AppData\Local\Google\Chrome\User Data')
        # 然后将配置好的对象放入ChromiumPage里
        # self.chrom = ChromiumPage(addr_or_opts=self.co)
        self.chrom = ChromiumPage()
        self.url = 'https://movie.douban.com/tv/'
        
    # 爬取网页 
    def get_html(self):
        self.chrom.get(self.url)
        response = self.chrom.html
        print(response)
    
if __name__ == "__main__":
    s = Spider()
    s.get_html()    