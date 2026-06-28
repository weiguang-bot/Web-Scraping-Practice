
'''
思路：
登录网页
'''
import time
import requests
import execjs

class Spider(object):
    def __init__(self):
        self.headers = {
            'content-type': 'application/json',
            'origin': 'https://www.wenjuan.com',
            'referer': 'https://www.wenjuan.com/login/',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36',
            'cookie': '_za=0im0OQ3oN1jrunn5brLyr8; _zver=c.1.0; origin_referer=www.google.com.hk; origin_path=/survey/; Hm_lvt_f0408cb7d2a91c6071945ba170b9decc=1773059228; HMACCOUNT=D20D74BA2C09E4BD; browser_id=69aebc9b432092efd4ba179e; new_register=1; ocpc_newm_flag=1; already_set_login_status=1; notify-center-change=true; is-bean-change=false; reg_type=|1773061729|444291981045fc1ad50952fa7ff3d35073d89bf9; sessionid=cmFoQktSRFBxTGsxbEczWDY5YWVjNjc1|1773061749|01632dd4937a8e02c92fa66c44fbecfa73589864; _zvt=1773059228146.1773061764043; Hm_lpvt_f0408cb7d2a91c6071945ba170b9decc=1773061767; _uetsid=4acae0801bb311f1ba1a05e4ddefa162; _uetvid=4acb02c01bb311f1b31fb3fbe2d8e655',
        }
        self.url='https://www.wenjuan.com/api/member/login/'
        self.data = self.parse_get_data()
        
    # 获取传入数据 data
    def parse_get_data(self):
        current_time = int(time.time() * 1000)
        return  {
            'account': '15054097068',
            'password': '23441cef1a90074251cfb4b249731f17',
            'redErrorMsg': False,
            'useErrorTip': False,
            'appkey': 'sqjDmXVd5LNYf9r4',
            'web_site': 'wenjuan_web',
            'timestamp': current_time,
            'signature': self.parse_get_sign(current_time),
        }
    #获取sign
    def parse_get_sign(self,time):
        n = [
            "sqjDmXVd5LNYf9r4",
            time,  #时间戳，一会改
            "wenjuan_web"
        ]
        with open('./问卷网/问卷网.js','r',encoding='utf-8') as f:
            # execjs.compile：表示加载f里面的所有js代码
            ctx = execjs.compile(f.read())
        # ctx.call表示调用哪一个函数
        data = ctx.call('get_sign',n)
        return data
    
    # 请求文件
    def parse_get(self):
        response = requests.post(url=self.url,json=self.data,headers=self.headers).json()
        print(response)
        
if __name__ == "__main__":
    s = Spider()
    s.parse_get()
    