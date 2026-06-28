import scrapy
from ..items import WangyiItem
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver

class NewsSpider(scrapy.Spider):
    name = "news"
    # allowed_domains = ["news.163.com"]
    start_urls = ["https://news.163.com/"]

    models_urls = []
    number = 1
    def __init__(self, name = None, **kwargs):
        super().__init__(name, **kwargs)
        option = Options()
        option.add_experimental_option('excludeSwitches', ['enable-automation'])
        option.add_experimental_option('useAutomationExtension', False)
        option.add_experimental_option('excludeSwitches', ['enable-logging'])
        option.add_argument("--no-sandbox")
        option.add_argument("--disable-dev-shm-usage")
        option.add_argument("--window-size=1920,1080")  # 建议设置窗口大小
        # option.add_argument('--headless')
        option.add_argument('--disable-gpu')
        service = Service(executable_path=ChromeDriverManager().install())
        self.bro = webdriver.Chrome(service=service,options=option)
    
    def closed(self,spider):
        self.bro.quit()
    
    #解析五大板块的详情url
    def parse(self, response):
        li_list = response.xpath('//div[@class="bd"]/div/ul/li')
        alist = [1,4]
        for index in alist:
            model_url = li_list[index].xpath('./a/@href').get()
            self.models_urls.append(model_url)
            
        for url in self.models_urls:
            yield scrapy.Request(url=url,callback=self.detail_parse)
            
    def detail_parse(self,response):
        div_list = response.xpath('//div[@class="ndi_main"]/div[@class="data_row news_article clearfix news_first"] | //div[@class="ndi_main"]/div[@class="data_row news_article clearfix "]')
        print(f'当前页面是{response.url},找到了{len(div_list)}\n')
        for div in div_list:
            item = WangyiItem()
            #注意这里如果是想相对于div这个的，那么xpath第一个必须要有.    前面那个div仅仅表示调用
            title = div.xpath('.//div[@class="news_title"]/h3/a/text()').get()
            item['title'] = title
            item['number'] = self.number
            self.number+=1
            content_url = div.xpath('.//div[@class="news_title"]/h3/a/@href').get()
            print(f"正在准备爬取第{item['number']}条数据，地址为{content_url}")
            yield scrapy.Request(url=content_url,callback=self.content_parse,meta={'item':item})
            
    def content_parse(self,response):
        item = response.meta['item']
        content = response.xpath('string(//div[@class="post_body"])').getall()
        content = ''.join(content)
        item['content'] = content
        yield item