from selenium import webdriver
from time import sleep
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

service = Service(executable_path=ChromeDriverManager().install())
bro = webdriver.Chrome(service=service)

bro.get('https://qzone.qq.com')

# 切换作用域
bro.switch_to.frame('login_frame')
# 标签定位与点击
pwdLogin = bro.find_element(By.ID,'switcher_plogin')
pwdLogin.click()

sleep(1)
WebDriverWait(bro,10).until(EC.presence_of_element_located((By.ID,'u')))

# 输入账号密码
zhanghao = bro.find_element(By.ID,'u')
zhanghao.send_keys('643976372@qq.com')
sleep(1)
pwd = bro.find_element(By.ID,'p')
pwd.send_keys('..20011220xue')
sleep(0.5)
login = bro.find_element(By.ID,'login_button')
login.click()

sleep(5)
bro.quit()
