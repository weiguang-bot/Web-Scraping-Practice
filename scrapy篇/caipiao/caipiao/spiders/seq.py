import scrapy
from selenium.webdriver import ChromeOptions
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from items import CaipiaoItem

class SeqSpider(scrapy.Spider):
    name = "seq"
    allowed_domains = ["datachart.500.com"]
    start_urls = ["https://datachart.500.com/ssq/"]
    
    def __init__(self, name = None, **kwargs):
        super().__init__(name, **kwargs)
        option = ChromeOptions()
        #用来伪装seleinum,不被别人识别出来
        #告诉浏览器的Blink引擎，"别启用那些自动化相关的特殊功能，就当我是普通用户"。
        option.add_argument("--disable-blink-features=AutomationControlled")
        #带个User-Agent头
        # option.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36')
        #禁用自动化拓展
        option.add_experimental_option("excludeSwitches", ["enable-automation"])
        option.add_experimental_option('useAutomationExtension', False)
        
        option.add_argument("--no-sandbox") #禁用沙盒，正常情况下，Chrome会在一个受限环境中运行，即使网页有恶意代码也伤害不到你的电脑，禁用掉直接访问系统资源
        option.add_argument("--disable-dev-shm-usage")  #本来是chrome会用一下块内存存储数据，禁用掉之后，强制Chrome使用普通磁盘存储临时文件
        option.add_argument("--window-size=1920,1080") #设置窗口大小
        option.add_argument('--disable-gpu')  #禁用gpu硬件加速
        # option.add_argument('--headless') #无头浏览器
        
        #自动配置webdriver驱动，不需要管版本型号
        service = Service(executable_path=ChromeDriverManager().install())
        self.bro = webdriver.Chrome(service=service,options=option)
        
    def closed(self,spider):
        self.bro.quit()
    def parse(self, response):
        tr_list = response.xpath('//*[@id="tdata"]/tr')
        for tr in tr_list:
            item = CaipiaoItem()
            #过滤掉没用的标签
            if tr.xpath('./@class').get() == 'tdbck':
                continue
            qishu = tr.xpath('./td[1]/text()').get().strip()
            red_ball = tr.xpath('./td[@class="chartBall01"]/text()').getall()
            blue_ball = tr.xpath('./td[@class="chartBall02"]/text()').get()
            item['qishu'] = qishu
            item['red_ball'] = red_ball
            item['blue_ball'] = blue_ball
            yield item

