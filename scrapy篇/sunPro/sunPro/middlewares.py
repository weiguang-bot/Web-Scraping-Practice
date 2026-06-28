# Define here the models for your spider middleware
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/spider-middleware.html

from scrapy import signals

# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class SunproSpiderMiddleware:
    # Not all methods need to be defined. If a method is not defined,
    # scrapy acts as if the spider middleware does not modify the
    # passed objects.

    @classmethod
    def from_crawler(cls, crawler):
        # This method is used by Scrapy to create your spiders.
        s = cls()
        crawler.signals.connect(s.spider_opened, signal=signals.spider_opened)
        return s

    def process_spider_input(self, response, spider):
        # Called for each response that goes through the spider
        # middleware and into the spider.

        # Should return None or raise an exception.
        return None

    def process_spider_output(self, response, result, spider):
        # Called with the results returned from the Spider, after
        # it has processed the response.

        # Must return an iterable of Request, or item objects.
        for i in result:
            yield i

    def process_spider_exception(self, response, exception, spider):
        # Called when a spider or process_spider_input() method
        # (from other spider middleware) raises an exception.

        # Should return either None or an iterable of Request or item objects.
        pass

    async def process_start(self, start):
        # Called with an async iterator over the spider start() method or the
        # maching method of an earlier spider middleware.
        async for item_or_request in start:
            yield item_or_request

    def spider_opened(self, spider):
        spider.logger.info("Spider opened: %s" % spider.name)


import scrapy
from scrapy.http import HtmlResponse
#处理selenium
class SunproDownloaderMiddleware:
    def process_response(self, request, response, spider):
        bro = spider.bro
        bro.get(request.url)
        sleep(0.5)
        page_text = bro.page_source
        print("中间件执行了")
        new_response = HtmlResponse(url=request.url,body=page_text,encoding='utf-8',request=request)
        return new_response


from time import sleep
#中间件 -cookies
class CookieDownloaderMiddleware(object):
    def process_request(self,request,spider):
        cookies_dict = self.get_cookies()
        sleep(1)
        request.cookies = cookies_dict
    
    def get_cookies(self):
        cookie_string = 'PHPSESSID=2teqm5mmc2bojgpsq1nopgijto; Hm_lvt_8634401b25f1b0008d9638ccfc17752d=1772588344; HMACCOUNT=D20D74BA2C09E4BD; Hm_lvt_3ac08b9ee936f8dd8b720065d8af23d0=1772588344; Hm_lpvt_8634401b25f1b0008d9638ccfc17752d=1772605146; Hm_lpvt_3ac08b9ee936f8dd8b720065d8af23d0=1772605146'
        cookie_dict = {}
        for kv in cookie_string.split(';'):
            k = kv.split('=')[0]
            v= kv.split('=')[1]
            cookie_dict[k] = v
        return cookie_dict