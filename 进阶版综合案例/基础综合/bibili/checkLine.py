import json
import random
import time
from itertools import islice
from typing import Generator

import requests

class Bilibili:
    '''
    cookies
        就是你的cookies值,为了模仿登录之后的状态
        bili_jct:就是防伪令牌
        SESSDATA:就是登录会话凭证
        有时候我们需要用更多的信息，b站验证没那么强而已
        注意：这种方式会过期，有时会使用自动获取cookie的，更安全
    '''
    cookies = {
        'bili_jct':'2af039722879763d6ef1f72dfe4a9544',
        'SESSDATA':'13fe0cb3%2C1788312073%2Cfaf4b%2A31CjAHbGLuA2TyZYU72UCkP9wwbscfaUrHyGf_ufvSP92zjMZ7D449XuU9-KrlxRREIjMSVi1QZGFqdDZmM2stc3gwS0huRldMS2pqOXdsRXRocnRocUZ0UmlHSlhlUE1RcENMcmRjTjR4bFVxcW5OZkd2SXluZ2JyLW5FeVY0WS0zZ1V3NENsUXd3IIEC'
    }
    headers: dict = {
        'accept': 'application/json, text/plain, */*',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36',
    }
    
    def __init__(self):
        # self.myId = '492636245'
        
        # self.myId = '297969127'
        
        self.apis = [
            'https://api.bilibili.com/x/msgfeed/like_detail',  # 查看点赞用户
            'https://api.vc.bilibili.com/svr_sync/v1/svr_sync/fetch_session_msgs',  # 获取私信内容
            'https://api.vc.bilibili.com/session_svr/v1/session_svr/get_sessions',  # 获取私信列表
            'https://api.vc.bilibili.com/web_im/v1/web_im/send_msg',  # 发送私信
            'https://api.bilibili.com/x/relation/modify',  # 拉黑用户, act:5拉黑， 6取消
        ]
        
        #获取数据类型
        self.dataProcessors = {
            'json': lambda resp:resp.json(),
            'text':lambda resp:resp.text,
        }
    
    def ajax_get(self,*,url,params,dataType,retry_times=5):
        """
        对接口发送get请求
        :param url: 发送请求的url
        :param params: 携带的参数，在api文档中获取
        :param dataType: 想要返回的数据类型
        :param retry_times: 出现异常的重试次数
        :return: 对于的数据类型
        """
        
        for _ in range(retry_times):
            try:
                response = requests.get(url=url,headers=self.headers,cookies=self.cookies,params=params)
                # 将结果转为指定的数据类型
                dataProcessor = self.dataProcessors.get(dataType)
                if dataProcessor:
                    return dataProcessor(response)
                raise ValueError(f"不支持的数据类型: {dataType}")
            except requests.RequestException:
                print(f'正在尝试，尝试次数：{_}/{retry_times}')
                time.sleep(3)
        else:
            raise requests.RequestException('超过重试次数也无法获取数据。。。。')
        
    def ajax_post(self,*,url,data,dataType,retry_times=5):
        """
        对接口发送post请求
        :param url: 发送请求的url
        :param data: 携带的参数，在api文档中获取
        :param dataType: 想要返回的数据类型
        :param retry_times: 出现异常的重试次数
        :return: 对于的数据类型
        """
        for _ in range(retry_times):
            try:
                response = requests.post(url=url,data=data,headers=self.headers,cookies=self.cookies)
                dataProcessors = self.dataProcessors.get(dataType)
                if dataProcessors:
                    return dataProcessors(response)
                raise ValueError(f"不支持的数据类型: {dataType}")
            except requests.RequestException:
                print(f'正在尝试，尝试次数：{_}/{retry_times}')
                time.sleep(3)
        else:
            raise requests.RequestException('超过重试次数也无法获取数据。。。。')
        
           
    #获取和某个用户的聊天记录
    def gst_chat_msg(self,mid):
        """
        获取和某个用户的聊天记录
        :param mid: 用户的mid
        :return: 消息记录的生成器
        """
        
        continuations = [{
            'sender_device_id': '1',
            'talker_id': mid,
            'session_type': '1',
            'size': '20',
            'build': '0',
            'mobi_app': 'web',
        }] 
        while continuations:
            continuation = continuations.pop()
            resp = self.ajax_get(url=self.apis[1],params=continuation,dataType='json')
            messages = resp.get('data').get('messages')
            if resp.get('data').get('has_more') == 1:
                continuations.append({
                    'sender_device_id': '1',
                    'talker_id': mid,
                    'session_type': '1',
                    'size': '20',
                    'build': '0',
                    'mobi_app': 'web',
                    'end_seqno': resp.get('data').get('min_seqno')
                })
            yield from self.__get_msg(messages,mid,self.myId)
    
    @staticmethod 
    def __get_msg(message,mid,me):
        sender = {
            mid:'对方发送',
            me:'自己发送'
        }
        for msg in message:
            chatInfo = json.loads(msg.get('content'))
            if isinstance(chatInfo,dict):
                # 将msg中的sender_id属性放到chatInfo中
                chatInfo['sender'] = sender[str(msg.get('sender_uid'))]
                yield chatInfo
        
        
    #返回私信列表
    def get_chat_list(self):
        """
        返回聊天列表
        :return: 聊天列表，携带有最后一条记录
        """
        continuations = [{
            'session_type': '1',
            'group_fold': '1',
            'unfollow_fold': '0',
            'sort_rule': '2',
            'build': '0',
            'mobi_app': 'web',
        }]
        while continuations:
            continuation = continuations.pop()
            resp = self.ajax_get(url=self.apis[2],params=continuation,dataType='json')
            sessionList = resp['data']['session_list']
            if resp['data']['has_more'] == 1:
                continuations.append({
                    'session_type': '1',
                    'group_fold': '1',
                    'unfollow_fold': '0',
                    'sort_rule': '2',
                    'build': '0',
                    'mobi_app': 'web',
                    'end_ts':sessionList[-1]['seeion_ts']
                })
            yield from self.__filter_session_list(sessionList)
    @staticmethod       
    def __filter_session_list(session_list):
        for session in session_list:
            yield {
                'sender_uid': session['last_msg']['sender_uid'],
                'mid': session.get('talker_id'),
                'session_ts': session.get('session_ts'),
                'last_msg': json.loads(session.get('last_msg').get('content')),
            }
            
            
if __name__ == "__main__":
    b = Bilibili()
    print("="*50)
    print("测试1：获取聊天记录")
    print("="*50)
    #与某人对话的那个id
    #点住那个人的对话框，然后再地址栏就会显示出来mid
    uid = '297969127'
    print(f"正在获取与用户 {uid} 的聊天记录...")
    
    msg_count = 0
    for msg in b.gst_chat_msg(mid=uid):
        print(f"[{msg['sender']}]: {msg.get('content', '')}")
        msg_count += 1
        if msg_count >= 10:  # 只显示前10条，避免太多
            print("... (只显示前10条)")
            break
    
    if msg_count == 0:
        print("没有获取到任何消息，可能的原因：")
        print("1. cookies无效或已过期")
        print("2. 你和这个用户没有私信记录")
        print("3. 这个mid不存在")
    
    # 测试2：获取私信列表
    print("\n" + "="*50)
    print("测试2：获取私信列表")
    print("="*50)
    
    chat_count = 0
    for chat in b.get_chat_list():
        print(f"对话用户: {chat['mid']}, 最后消息: {chat['last_msg']}")
        chat_count += 1
        if chat_count >= 5:
            break   
