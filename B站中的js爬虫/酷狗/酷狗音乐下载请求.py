'''
酷狗音乐下载
涉及到bas5加密算法
立项sign
'''

'''
思路分析：
用户的输入：可以下载任意输入的搜索结果的歌曲

2.歌曲下载
一定要找到歌曲本身的下载地址，可以这样：你先找一个network中的media，说明是媒体文件
https://webfs.kugou.com/202603081713/3099bff58b3778d28f7dd9787f5b0e11/v3/b3a52a7a958bf0aed0ebfba2e9a818b7/yp/p_0_960115/ap1014_us1967882611_mii0w1iw8z2ai2iphcu80ooo2ki81120_pi406_mx32100650_s1682712667.mp3

'''
import time
import hashlib
import requests
import json
import os

class Spider:
    
    #先创建个文件夹
    #getcwd()表明获得根目录地址
    os_path = os.getcwd() + f'/酷狗'
    if not os.path.exists(os_path):
        os.makedirs(os_path)
    
    
    def __init__(self):
        # 准备工作
        self.user_input= input('请输入爬取下载的歌手：')
        self.user_input = '周杰伦'
        
        # 定义请求头
        # 不区分大小写
        self.headers = {
            'user-agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36",
            'cookie': 'kg_mid=bc2b607a0ef7cc5461caaea2eeaf75ea; Hm_lvt_aedee6983d4cfc62f509129360d6bb3d=1772952234; HMACCOUNT=D20D74BA2C09E4BD; kg_dfid=3f0FXo3zNugk240YJb0Hg6mu; kg_dfid_collect=d41d8cd98f00b204e9800998ecf8427e; KuGoo=KugooID=1967882611&KugooPwd=E02A27C2B3D6DECE8865FD06C8B55EEB&NickName=%u5fae%u5149&Pic=http://imge.kugou.com/kugouicon/165/20220528/20220528054510205249.jpg&RegState=1&RegFrom=&t=51c20b424debc7f75512eb8b26173aa051a72e5b886693279b76817bf1762311&t_ts=1772952268&t_key=&a_id=1014&ct=1772952268&UserName=%u006b%u0067%u006f%u0070%u0065%u006e%u0031%u0039%u0036%u0037%u0038%u0038%u0032%u0036%u0031%u0031; KugooID=1967882611; t=51c20b424debc7f75512eb8b26173aa051a72e5b886693279b76817bf1762311; a_id=1014; UserName=%u006b%u0067%u006f%u0070%u0065%u006e%u0031%u0039%u0036%u0037%u0038%u0038%u0032%u0036%u0031%u0031; mid=bc2b607a0ef7cc5461caaea2eeaf75ea; dfid=3f0FXo3zNugk240YJb0Hg6mu; Hm_lpvt_aedee6983d4cfc62f509129360d6bb3d=1772957551'
        }
        #为歌曲保存创建文件夹
        self.down_path= self.os_path + f"/{self.user_input}/"
        if not os.path.exists(self.down_path):
            os.makedirs(self.down_path)
        
    def parse_sign_data(self,t):
        """_summary_
        执行sign加密
        Args:
            t (_type_): _description_
        """

        s = [
            "NVPh5oo715z5DIWAeQlhMDsWXXQV4hwt",
            "appid=1014",
            "bitrate=0",
            "callback=callback123",
            f"clienttime={t}",
            "clientver=1000",
            "dfid=3f0FXo3zNugk240YJb0Hg6mu",
            "filter=10",
            "inputtype=0",
            "iscorrection=1",
            "isfuzzy=0",
            f"keyword={self.user_input}",
            "mid=bc2b607a0ef7cc5461caaea2eeaf75ea",
            "page=1",
            "pagesize=30",
            "platform=WebFilter",
            "privilege_filter=0",
            "srcappid=2919",
            "token=51c20b424debc7f75512eb8b26173aa051a72e5b886693279b76817bf1762311",
            "userid=1967882611",
            "uuid=bc2b607a0ef7cc5461caaea2eeaf75ea",
            "NVPh5oo715z5DIWAeQlhMDsWXXQV4hwt"
        ]
        
        '''
        因为哈希只吃字节，而
        .encode() (编码): * 方向： 字符串 $\rightarrow$ 字节 (String $\rightarrow$ Bytes)。
        .decode() (解码):
        注意：同一个文本，不同格式的编码生成的字节是不一样的
        '''
        sign = hashlib.md5(''.join(s).encode('utf-8')).hexdigest()
        return sign
        
    def parse_search_url_request(self):
        """
        构建搜索请求
        :return:
        """
        # 只要?前面的那一部分，后面的用params装起来
        url = 'https://complexsearch.kugou.com/v2/search/song'
        #生成个时间戳
        # 需不需要*1000，那得看人家的
        t = int(time.time() * 1000)
        params = {
            'callback': 'callback123',
            'srcappid': '2919',
            'clientver': '1000',
            'clienttime': f'{t}',
            'mid': 'bc2b607a0ef7cc5461caaea2eeaf75ea',
            'uuid': 'bc2b607a0ef7cc5461caaea2eeaf75ea',
            'dfid': '3f0FXo3zNugk240YJb0Hg6mu',
            'keyword': f'{self.user_input}',
            'page': '1',
            'pagesize': '30',
            'bitrate': '0',
            'isfuzzy': '0',
            'inputtype': '0',
            'platform': 'WebFilter',
            'userid': '1967882611',
            'iscorrection': '1',
            'privilege_filter': '0',
            'filter': '10',
            'token': '51c20b424debc7f75512eb8b26173aa051a72e5b886693279b76817bf1762311',
            'appid': '1014',
            'signature': self.parse_sign_data(t),
        }
        
        #切记这个不是直接返回的json，是一个callback对象，因此我们将他转为文本，饭后再切片
        response= requests.get(url,headers=self.headers,params=params).content.decode('utf-8')[12:-2]
        # print(response)
        json_data = json.loads(response)
        
        #提取歌曲列表
        song_list = json_data['data']['lists']
        self.parse_song_load(song_list)
        
    def parse_song_load(self,song_list):
        """_summary_
            构建歌曲下载过程
        Args:
            song_list (_type_): 歌曲列表
        """
        for song in song_list:
            t = int(time.time() * 1000)
            # 提取歌曲名称
            name = song['FileName']
            s = [
                "NVPh5oo715z5DIWAeQlhMDsWXXQV4hwt",
                "appid=1014",
                f"clienttime={t}",
                "clientver=20000",
                "dfid=3f0FXo3zNugk240YJb0Hg6mu",
                f"encode_album_audio_id={song['EMixSongID']}",
                "mid=bc2b607a0ef7cc5461caaea2eeaf75ea",
                "platid=4",
                "srcappid=2919",
                "token=51c20b424debc7f75512eb8b26173aa051a72e5b886693279b76817bf1762311",
                "userid=1967882611",
                "uuid=bc2b607a0ef7cc5461caaea2eeaf75ea",
                "NVPh5oo715z5DIWAeQlhMDsWXXQV4hwt"
            ]
            sign = hashlib.md5(''.join(s).encode('utf-8')).hexdigest()
            url = 'https://wwwapi.kugou.com/play/songinfo'
            self.headers['referer'] = 'https://www.kugou.com/'
            params = {
                'srcappid': '2919',
                'clientver': '20000',
                'clienttime': f'{t}',
                'mid': 'bc2b607a0ef7cc5461caaea2eeaf75ea',
                'uuid': 'bc2b607a0ef7cc5461caaea2eeaf75ea',
                'dfid': '3f0FXo3zNugk240YJb0Hg6mu',
                'appid': '1014',
                'platid': '4',
                'encode_album_audio_id': f'{song["EMixSongID"]}',
                'token': '51c20b424debc7f75512eb8b26173aa051a72e5b886693279b76817bf1762311',
                'userid': '1967882611',
                'signature': sign,
            }
            response = requests.get(url=url,params=params,headers=self.headers).json()
            #取下载地址
            mp3_url = response['data']['play_url']
            self.parse_save_data(mp3_url=mp3_url,name=name)
            
    def parse_save_data(self,mp3_url,name):
        """_summary_

        Args:
            mp3_url (_type_): mp3下载地址
            name (_type_): 音乐名
        """
        #获取歌曲的二进制数据
        data = requests.get(url=mp3_url).content
        with open(self.down_path + name + '.m4a','wb') as f:
            f.write(data)
        print(f"歌曲：{name}-----下载完成")
        
        
        
if __name__ == "__main__":
    s = Spider()
    s.parse_search_url_request()