import scrapy
from selenium.webdriver import ChromeOptions
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import Rule, CrawlSpider
from ..items import SunproItem
import re

class SunSpider(CrawlSpider):
    name = "sun"
    # allowed_domains = ["wz.sun0769.com"]
    start_urls = ["https://wz.sun0769.com/political/index/politicsNewest"]

    #selenium的配置
    def __init__(self, name = None, **kwargs):
        super().__init__(name, **kwargs)
        option = ChromeOptions()
        option.add_experimental_option('excludeSwitches', ['enable-automation'])
        option.add_experimental_option('excludeSwitches', ['enable-logging'])
        option.add_argument("--no-sandbox")
        option.add_argument("--disable-dev-shm-usage")
        option.add_argument("--window-size=1920,1080")  # 建议设置窗口大小
        # option.add_argument('--headless')
        option.add_argument('--disable-gpu')
        option.add_argument('blink-settings=imagesEnabled=false')
        service = Service(executable_path=ChromeDriverManager().install())
        self.bro = webdriver.Chrome(service=service,options=option)
        
    def close(self):
        self.bro.quit()
        
    '''
    链接提取器
        由 LinkExtractor和rule组合组成
        作用：
            LinkExtractor(allow=r'正则表达式',restrict_xpaths='提取哪个区域的链接，一般是分页那块') ：就像是眼睛，看到指定格式的链接就会提取出来，起到一个自动翻页的功能
            Rule(看到哪些链接，该做什么事) ：就像是大脑，决定看到那些链接后该怎么做
            注意：Rule只是指了条路（带着），并没有发起请求
            注意：LinkExtractor提取链接后会给调度去然后去下载下一个页面，这样就会一个接着一个页面去下载
            注意：并且还会自动去重，已经请求过的分页不会重复请求
    '''    
    link = LinkExtractor(allow=r'id=1&page=\d',restrict_xpaths='//div[@class="page_div"]/a')
    
    # follow=True 的意思是：在新页面上继续应用提取规则！
    rules = (
        Rule(link,callback='parse_item',follow=True),
    )
    
    # 下面涉及到两个界面的拼接
    #解析投诉的编号和标题
    def parse_item(self,response):
        li_list = response.xpath('/html/body/div[2]/div[3]/ul[2]/li')
        for li in li_list:
            item = SunproItem()
            number = li.xpath('./span[1]/text()').get()
            item['number'] = number
            status = li.xpath('./span[2]/text()').get().strip()
            item['status'] = status
            title = li.xpath('./span[3]/a/text()').get()
            item['title'] = title
            detail_url = 'https://wz.sun0769.com' + li.xpath('./span[3]/a/@href').get()
            yield scrapy.Request(url=detail_url,callback=self.parse_detail,meta={'item':item})
            
    #解析投诉具体内容
    def parse_detail(self, response):
        item = response.meta['item']
        content = response.xpath('//div[contains(@class,"content")]//text()').getall()
        content = ''.join(content)
        item['content'] = content
        city = response.xpath('//span[contains(text(),"来自：")]/text()').get()
        c = re.sub(' 来自：', '', city)
        C = re.sub(' ', '', c)
        item['city'] = C
        time = response.xpath('//p[@class="ft12"][2]/text()').get()
        item['time'] = time
        yield item

    def parse(self,spider):
        pass