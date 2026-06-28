import scrapy
from ..items import ImgsproItem
import re
from time import sleep

class ImgSpider(scrapy.Spider):
    name = "img"
    # allowed_domains = ["sc.chinaz.com"]
    start_urls = ["https://sc.chinaz.com/tupian/"]
    page_num=2

    def parse(self, response):
        div_list = response.xpath('//body/div[3]/div[2]/div')
        sleep(1)
        for div in div_list:
            item = ImgsproItem()
            img_name = div.xpath('./img/@alt').getall()
            img_name = ''.join(img_name) + '.jpg'
            item['img_name'] = img_name
            img_src = div.xpath('./img/@data-original').getall()
            img_src = 'https:'+ ''.join(img_src)
            s = re.sub('_s','',img_src)
            item['img_src'] = s
            
            yield item
        
        #另一种分页方式
        if self.page_num <=2:
            new_url = f'https://sc.chinaz.com/tupian/index_{self.page_num}.html'
            self.page_num+=1
            yield scrapy.Request(new_url,callback=self.parse)