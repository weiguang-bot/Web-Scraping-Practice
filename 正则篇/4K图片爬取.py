import requests
from lxml import etree
import urllib3
import os
from time import sleep

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

#获取爬取网页出现中文乱码的现象
def rebuilt_language(url,headers):
    # verify=False：跳过SSL证书验证
    response = requests.get(url=url,headers=headers,verify=False)
    return response

if __name__ == "__main__":
    headers = {
        #'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/104.0.0.0 Safari/537.36'
    }
    i = -1
    if not os.path.exists('./picLibs'):
        os.mkdir('./picLibs')
    url = 'https://pic.netbian.com/4kmeinv/index_%d.html'
    pageNum = 1
    src_list = []
    img_name_list = []
    for pageNum in range(1,2):
        if pageNum == 1:
            new_url = 'https://pic.netbian.com/4kmeinv/index.html'
        else:
            new_url = format(url % pageNum)
        page_text=rebuilt_language(url=new_url,headers=headers).text
        tree = etree.HTML(page_text)
        #先找li标签
        li_list = tree.xpath('//div[@class="slist"]//li')
        for li in li_list:
            src = 'https://pic.netbian.com' + li.xpath('./a/img/@src')[0]
            src_list.append(src)
            img_name = li.xpath('./a/img/@alt')[0] + '.jpg'
            #解决中文乱码的问题,因为pythonn可能会把信息按iso-8859-1编译，因此我们先用encode将编译后的编译成源码，然后用gbk进行解析
            # img_name = img_name.encode('iso-8859-1').decode('gbk')
            img_name_list.append(img_name)
        sleep(0.5)   
            
    #请求图片并持续化存储
    for img_url in src_list:
        i = i+1
        img_data = requests.get(url=img_url,headers=headers).content
        img_path = './picLibs/' + img_name_list[i]
        with open(img_path,'wb') as f:
            f.write(img_data)
            print(img_name_list[i]+'下载成功')
        sleep(0.5)
        
            