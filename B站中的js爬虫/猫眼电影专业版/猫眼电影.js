str="method=GET&timeStamp=1773120080935&User-Agent=TW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzE0NS4wLjAuMCBTYWZhcmkvNTM3LjM2&index=307&channelId=40009&sVersion=2&key=A013F70DB97834C0A5492378BD76C53A"//需要变得
// timeStamp=1773105100821
// index=757





const { time, log } = require('console');
const crypto = require('crypto');

// 这一行效果等于你的 new Md5(true).update(message)[outputType]();
// const userAgent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36";



function get_b64_ua(userAgent){
    b64_ua= Buffer.from(userAgent, 'latin1').toString('base64');
    return b64_ua
}
// var timeStamp = Date.now();
// var index = Math.floor(1000 * Math.random() + 1);
// var userAgent ='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36';
function get_data(index,time,userAgent){
    pre_data = 'method=GET&timeStamp='+time+'&User-Agent='+get_b64_ua(userAgent)+'&index='+index+'&channelId=40009&sVersion=2&key=A013F70DB97834C0A5492378BD76C53A'
    pre_data = pre_data.replace(/\s+/g, ' ')
    str = str.replace(/\s+/g, ' ')
    console.log(pre_data);
    console.log(str);
    
    var signature = crypto.createHash('md5').update(pre_data).digest('hex');
    // console.log(signature);
    return signature
    
}
// console.log(get_data(index,timeStamp,userAgent));



