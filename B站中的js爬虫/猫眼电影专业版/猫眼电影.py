
'''
思路：
就是获取票房网页，通过解密pyload的内容
'''

import time
import requests
import math
import execjs,random,json

class Spider(object):
    def __init__(self):
        self.headers = {
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'zh-CN,zh;q=0.9',
            'Cache-Control': 'no-cache',
            'Connection': 'keep-alive',
            'M-APPKEY': 'fe_com.sankuai.movie.fe.ipro',
            'M-TRACEID': '7075157395495809281',
            'Pragma': 'no-cache',
            'Referer': 'https://piaofang.maoyan.com/dashboard',
            'Sec-Fetch-Dest': 'empty',
            'Sec-Fetch-Mode': 'cors',
            'Sec-Fetch-Site': 'same-origin',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36',
            'mygsig': '{"m1":"0.0.3","m2":0,"m3":"0.0.67_tool","ms1":"83475fc7802fafdbd515f645aeb48df5","ts":1773120345002,"ts1":1773118985008}',
            'sec-ch-ua': '"Not:A-Brand";v="99", "Google Chrome";v="145", "Chromium";v="145"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'uid': 'cd5815c6a39afad1986c6e756f4299ec861a5865',
            # 'Cookie': '_lxsdk_cuid=19af1523db2c8-06093bd8c37ef98-26061a51-fa000-19af1523db2c8; _ga=GA1.1.24056673.1764985291; _lxsdk=72AB8A301C1D11F196854FDE53E43179C64F3F74E74947C08C3FFA9E3598F26A; _ga_WN80P4PSY7=GS2.1.s1773104827$o3$g1$t1773104930$j60$l0$h0; _lx_utm=utm_source%3Dgoogle%26utm_medium%3Dorganic; _lxsdk_s=19cd620917c-015-785-73b%7C%7C2',
}
        self.url = 'https://piaofang.maoyan.com/i/api/dashboard-ajax'
    #获取params
    def parse_get_params(self,timeStamp,index):
        
        with open('./猫眼电影专业版/猫眼电影.js','r',encoding='utf-8') as f:
            ext = execjs.compile(f.read())
        signKey = ext.call('get_data',index,timeStamp,self.headers['User-Agent'])
        
        return {
            'orderType': '0',
            'uuid': '19af1523db2c8-06093bd8c37ef98-26061a51-fa000-19af1523db2c8',
            'timeStamp': f'{timeStamp}',
            'User-Agent': ext.call('get_b64_ua',self.headers['User-Agent']),
            'index': f'{index}',
            'channelId': '40009',
            'sVersion': '2',
            'signKey': signKey,
            'WuKongReady': 'h5',
        }
    def parse_get(self):
        # timeStamp = int(time.time() * 1000)
        # index = math.floor(1000 * random.random() + 1)
        # params = self.parse_get_params(timeStamp,index)
        # print('params:',params)
        
        # try:
        #     mygsig_obj = json.loads(self.headers['mygsig'])
        #     mygsig_obj['ts'] = timeStamp  # 让它和 params 里的时间对齐
        #     # 如果 ms1 是根据时间算的，这里可能还会报错，但先尝试同步 ts
        #     self.headers['mygsig'] = json.dumps(mygsig_obj, separators=(',', ':'))
        # except Exception as e:
        #     print(f"mygsig 处理出错: {e}")

        # # 4. 关键：同步 signKey 到 Headers
        # self.headers['signKey'] = params['signKey']
        # ⚠️ 关键点：不要用 time.time()，用你抓包成功的那个时间戳
        
        
        # 这样 signKey 和 mygsig 里的 ts 是匹配的
        fixed_ts = 1773120344483 
        
        # index 可以尝试稍微变动，或者也先固定
        index = 229 
        
        # 1. 重新生成对应这个老时间的 signKey
        # 虽然时间老，但只要 signKey 的算法是对的，后端会校验通过
        params = self.parse_get_params(fixed_ts, index)
        
        # 2. Header 保持抓包时的原样，只需更新 signKey
        self.headers['signKey'] = params['signKey']
        
        # 3. 确保 mygsig 里的 ts 和上面的 fixed_ts 完全一致
        # 你之前抓包的 mygsig 里 ts 是 1773120345002，差了几百毫秒没关系
        # 但如果 403，请把 params['timeStamp'] 改成跟 mygsig['ts'] 绝对一致
        
        response = requests.get(url=self.url, params=params, headers=self.headers)
        print(response.text)
        print('headers:',self.headers)
        response = requests.get(url=self.url,params=params,headers=self.headers)
        print(response.text)

if __name__ == "__main__":
    s = Spider()
    s.parse_get()