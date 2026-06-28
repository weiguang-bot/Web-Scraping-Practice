# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class SunproPipeline:
    def process_item(self, item, spider):
        return item

import pymysql
class mysqlPipLine(object):
    conn=None
    coursor = None
    #先打开，记得关
    def open_spider(self,spider):
        self.conn = pymysql.connect(user='root',host='localhost',passwd='root',port=3306,db='bossjob',charset='utf8')
        
    def process_item(self,item,spider):
        self.coursor = self.conn.cursor()
        try:
            self.coursor.execute('insert into new values("%s","%s","%s","%s","%s","%s")' % (item['number'], item['title'], item['content'], item['status'], item['city'], item['time']))
            self.conn.commit()
            print('成功插入编号为',item['number'],'的数据')
        except Exception as e:
            print(e)
            print('error!')
            self.conn.rollback()
            
        return item
    def close_item(self,spider):
        self.coursor.close()
        self.conn.close()