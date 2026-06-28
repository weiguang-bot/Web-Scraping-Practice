import requests
from lxml import etree
import os

if __name__ == '__main__':
    headers = {
        "User-Agent":'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/107.0.0.0 Safari/537.36'
    }
    url0='https://sc.chinaz.com/jianli/free.html'
    url='https://sc.chinaz.com/jianli/free_%d.html'
    pageNum=1
    download_list = []
    download_name_list=[]
    #没有文件夹就创建个文件夹
    if not os.path.exists('./CV_woban'):
        os.mkdir("./CV_woban")
    for pageNum in range(1,3):
        if pageNum == 1:
            new_url = url0
        else:
            new_url = format(url % pageNum)
        page_text = requests.get(url=new_url,headers=headers).text
        tree = etree.HTML(page_text)
        cv_info_list = tree.xpath('//div[@id="container"]/div')
        for cv in cv_info_list:
            cv_src = cv.xpath(".//a[1]/@href")[0]
            cv_text = requests.get(url=cv_src,headers=headers).text
            ctree = etree.HTML(cv_text)
            download_src = ctree.xpath('//div[@class="down_wrap"]/div[2]/ul/li/a/@href')[0]
            download_list.append(download_src)
            download_src_name = ctree.xpath('//div[@class="bgwhite"]//h1/text()')[0]
            download_src_name = download_src_name.encode('iso-8859-1').decode('utf-8') + '.rar'
            download_name_list.append(download_src_name)
    #批量下载简历
    i= -1
    for cvv in download_list:
        i = i+1
        cvv = download_list[i]
        cv_content = requests.get(url=cvv,headers=headers).content
        cv_path='CV_woban/' + download_name_list[i]
        with open(cv_path, 'wb') as fp:
            fp.write(cv_content)
            print(download_name_list[i]+"下载完成")
    print('over!')        
            
        