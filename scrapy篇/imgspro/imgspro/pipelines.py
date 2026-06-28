# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class ImgsproPipeline:
    def process_item(self, item, spider):
        print(item)
        return item

import scrapy
from scrapy.pipelines.images import ImagesPipeline
import re

class imgsPipLine(ImagesPipeline):
    def get_media_requests(self, item, info):
        yield scrapy.Request(
            url=item['img_src'],
            meta={'item':item},
            # 添加请求头防止防盗链
            headers={'Referer':'https://sc.chinaz.com/'}
        )
    
    #注意这里不会自动传item对象
    def file_path(self, request, response = None, info = None, *, item = None):
        item = request.meta['item']
        name = item['img_name']
        name = re.sub(r'[\\/:*?"<>|]','_',name)
        return name
    
    def item_completed(self, results, item, info):
        if not results[0][0]:
            print(f"文件下载失败",{item['img_src']})
        return item