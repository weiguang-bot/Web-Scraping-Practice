from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from time import sleep

service = Service(executable_path=ChromeDriverManager().install())
bro = webdriver.Chrome(service=service)

bro.get('https://www.runoob.com/try/try.php?filename=jqueryui-api-droppable')
bro.switch_to.frame('iframeResult')

start_div = bro.find_element(By.ID,'draggable')
end_div = bro.find_element(By.ID,'droppable')

action = ActionChains(bro)
#方法一
# action.drag_and_drop(start_div,end_div).perform()
#方法二
# action.drag_and_drop_by_offset(start_div,100,0).perform()
#方法三
action.click_and_hold(start_div)
for i in range(1,6):
    action.move_by_offset(55,0).perform()
    sleep(0.2)

action.release()
sleep(5)
bro.quit()