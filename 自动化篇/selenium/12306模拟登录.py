from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from time import sleep
from selenium.webdriver import ActionChains
from selenium.webdriver import ChromeOptions
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 实现让selenium规避被检测到的风险
option = ChromeOptions()
option.add_experimental_option('excludeSwitches', ['enable-logging'])
option.add_experimental_option("excludeSwitches", ['enable-automation'])
option.add_argument("--no-sandbox")
option.add_argument("--disable-dev-shm-usage")
option.add_argument("--window-size=1920,1080")  # 建议设置窗口大小
# option.add_argument('--headless')
option.add_argument('--disable-gpu')

service = Service(executable_path=ChromeDriverManager().install())
bro = webdriver.Chrome(service=service, options=option)




# 去除特征识别 防止服务器识别到的selenium的特征从而阻止后续的滑动验证
bro.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
  "source": """
    Object.defineProperty(navigator, 'webdriver', {
      get: () => undefined
    })
  """
})

bro.get('https://kyfw.12306.cn/otn/resources/login.html')
bro.maximize_window()

# 标签定位
user = bro.find_element(By.ID,'J-userName')
pwd = bro.find_element(By.ID,'J-password')

# 传入数据
user.send_keys('15054097068')
sleep(1)
pwd.send_keys('XUE2001xue')
sleep(1)

# 登录
login = bro.find_element(By.ID,'J-login')
login.click()
sleep(2)

# slide = bro.find_element(By.ID, 'nc_1_n1z')

# 处理短信验证码和身份证验证
try:
    print("需要短信验证码和身份证验证...")
    
    # 等待短信验证码和身份证验证页面出现
    # 身份证后四位输入框
    WebDriverWait(bro, 10).until(
        EC.presence_of_element_located((By.ID, 'id_card'))  # 假设的ID，需要根据实际页面确认
    )
    
    # 方法1：自动输入（如果知道身份证后四位）
    # 请将下面的'1234'替换为实际的身份证后四位
    # id_card_last4 = input("请输入身份证后四位: ")
    id_card_last4 = '5234'
    id_input = bro.find_element(By.ID, 'id_card')  # 需要确认实际的ID
    id_input.send_keys(id_card_last4)
    sleep(1)
    
    # 点击获取短信验证码按钮
    get_sms_btn = bro.find_element(By.ID, 'verification_code')  # 需要确认实际的ID
    get_sms_btn.click()
    sleep(2)
    
    # 等待用户输入短信验证码
    sms_code = input("请输入手机收到的短信验证码: ")
    sms_input = bro.find_element(By.ID, 'code')  # 需要确认实际的ID
    sms_input.send_keys(sms_code)
    sleep(1)
    
    # 点击确认/登录按钮
    confirm_btn = bro.find_element(By.ID, 'sureClick')  # 需要确认实际的ID
    confirm_btn.click()
    sleep(3)
    
except Exception as e:
    print(f"验证处理失败: {e}")
    # 方法2：等待用户手动操作（如果自动输入失败）
    print("请手动完成短信验证码和身份证验证，程序将在30秒后继续...")
    sleep(30)


# # 验证码
# action = ActionChains(bro)
# action.click_and_hold(slide)
# action.move_by_offset(300, 0).perform()
# sleep(2)
# # 点击确定
# ok = bro.find_element(By.CLASS_NAME,'btn')
# ok.click()
# sleep(2)

sleep(2)
WebDriverWait(bro,10).until(EC.presence_of_element_located((By.XPATH,'//li[@id="J-index"]/a')))

ticket = bro.find_element(By.XPATH,'//li[@id="J-index"]/a')
ticket.click()
sleep(2)

# 输入查询车站
From = bro.find_element(By.ID,'fromStationText')
From.click()
From.send_keys('菏泽')
From.send_keys(Keys.ENTER)
sleep(0.5)

To = bro.find_element(By.ID,'toStationText')
To.click()
To.send_keys('哈尔滨')
To.send_keys(Keys.ENTER)
sleep(0.5)

# 找到出发站、到达站的隐藏HTML标签
js = "document.getElementById('train_date').removeAttribute('readonly')"  # 去除日期栏只读属性
bro.execute_script(js)

# 选择日期
data = bro.find_element(By.ID,'train_date')
data.clear()
data.send_keys('2026-03-10')
data.send_keys(Keys.ENTER)
sleep(0.5)

# 查询
find = bro.find_element(By.ID,'search_one')
find.click()
sleep(2)

# 关闭浏览器
# sleep(5)
# bro.quit()
