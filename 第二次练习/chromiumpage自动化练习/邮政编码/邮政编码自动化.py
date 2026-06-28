

'''
思路：
通过在网页输入一个城市
然后他会弹出一个网页，那那个网页的数据保存到数据库中
'''

from DrissionPage import ChromiumPage
import pandas
from sqlalchemy import create_engine

def chrom_find_and_click():
    #先去用chromiumpage找到并输入内容
    chrom = ChromiumPage()
    chrom.get('https://www.youbianku.com/%E9%A6%96%E9%A1%B5')
    chrom.ele('#mySearchInput').clear().input('菏泽')
    chrom.wait(1)
    # chrom.listen.start('https://www.youbianku.com/%E8%8F%8F%E6%B3%BD')
    chrom.ele('#mySearchButton').click()
    # rep = chrom.listen.wait()
    # print(chrom.html)
    data = get_data(chrom)
    save_txt_data(data=data)
    
def get_data(chrom):
    """
    拿取数据
    """
    table = chrom.ele('xpath://div[@class="tabel_response view-content-scroll top-space"]/table[@class="zipcode-datas"]')
    response = table.texts()
    return response
def save_txt_data(data):
    """
    保存数据

    Args:
        data (列表): 数据
    """
    #保存到text文件
    with open('邮政编码.txt','w+',encoding='utf-8') as f:
        f.write(data[0])
    print('数据保存成功')
    
    
    
    
def save_sql_data():
    #数据处理后保存到sql文件
    with open('./邮政编码.txt','r+',encoding='utf-8') as f:
        data = f.read()
    data = process_data(data)
    coon = create_engine('mysql+pymysql://root:root@localhost:3306/youzheng?charset=utf8')
    data.to_sql(name = 'youzheng_table',con=coon,if_exists='append')
    
def process_data(data):
    """
    处理数据为pandas格式

    Args:
        data (_type_): 数据
    """
    data = data.split('\n')
    c_data = []
    result_data = []
    for i in range(0,8):
        if i==4:
            result_data.append(c_data)
            c_data = []
        elif i == 7:
            result_data.append(c_data)
            c_data = []
        c_data.append(data[i].strip())
    for i in range(8,len(data)):
        c_data = data[i].split('\t')
        result_data.append(c_data)
    pd = pandas.DataFrame(result_data[1:len(result_data)],columns=result_data[0])
    print(pd)
    return pd
    
    
if __name__ == "__main__":
    # chrom_find_and_click()
    
    
    # process_data(data=data)
    save_sql_data()