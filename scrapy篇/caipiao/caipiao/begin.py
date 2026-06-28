from scrapy.cmdline import execute

#注意get_data是你想debug的那个文件名
execute('scrapy crawl seq'.split())
# execute(['scrapy', 'crawl', 'get_data'])