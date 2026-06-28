import requests
from lxml import etree
from time import sleep

if __name__ == "__main__":
    headers = {
        "User-Agent":'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/104.0.0.0 Safari/537.36'
    }
    url = 'https://sh.58.com/ershoufang/p%d/?PGTID=0d30000c-0000-29ae-7e55-325dea512f8d'
    pageNum=1
    with open('58.txt','w',encoding='utf-8') as fp:
        for pageNum in range(1,3):
            new_url = format(url % pageNum)
            page_text = requests.get(new_url,headers=headers).text
            tree = etree.HTML(page_text)
            tongji_list = tree.xpath('//section[@class="list"]/div')
            for li in tongji_list:
                if li.xpath('./a/div[2]//h3/text()'):
                    title = li.xpath('./a/div[2]//h3/text()')[0]
                    print(title)
                    fp.write(title + '\n')
            sleep(0.5) 
    print('over!')