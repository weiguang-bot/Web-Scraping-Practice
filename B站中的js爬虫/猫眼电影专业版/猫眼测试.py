import requests

cookies = {
    '_lxsdk_cuid': '19af1523db2c8-06093bd8c37ef98-26061a51-fa000-19af1523db2c8',
    '_ga': 'GA1.1.24056673.1764985291',
    '_lxsdk': '72AB8A301C1D11F196854FDE53E43179C64F3F74E74947C08C3FFA9E3598F26A',
    '_ga_WN80P4PSY7': 'GS2.1.s1773104827$o3$g1$t1773104930$j60$l0$h0',
    '_lx_utm': 'utm_source%3Dgoogle%26utm_medium%3Dorganic',
    '_lxsdk_s': '19cd620917c-015-785-73b%7C%7C2',
}

headers = {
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

params = {
    'orderType': '0',
    'uuid': '19af1523db2c8-06093bd8c37ef98-26061a51-fa000-19af1523db2c8',
    'timeStamp': '1773120344483',
    'User-Agent': 'TW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzE0NS4wLjAuMCBTYWZhcmkvNTM3LjM2',
    'index': '229',
    'channelId': '40009',
    'sVersion': '2',
    'signKey': '0adcce68782ca6885e4411c62f614e73',
    'WuKongReady': 'h5',
}

response = requests.get('https://piaofang.maoyan.com/i/api/dashboard-ajax', params=params, cookies=cookies, headers=headers)
print(response.json())