from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

url = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
username = "Admin"
Password = "admin123"
submit_button = '//button[@type="submit"]'
#def function below
def submit_form(driver):
    driver.find_element(By.XPATH,submit_button).click()

#site link below
driver.get(url)

wait = WebDriverWait(driver,30)
#user_name_input = driver.find_element(By.NAME,"username")
user_name_input =wait.until(
    EC.visibility_of_element_located((By.NAME,"username"))
)
user_name_input.send_keys(username)

user_pass_input = driver.find_element(By.NAME,"password")
user_pass_input.send_keys(Password)

#user_login_button = driver.find_element(By.XPATH,'//*[@id="app"]/div[1]/div/div[1]/div/div[2]/div[2]/form/div[3]/button')
#user_login_button = driver.find_element(By.XPATH,submit_button)
#user_login_button.click()
submit_form(driver)

#wait.until(EC.visibility_of_element_located((By.XPATH,'//*[@id="qxiRSnlh"]')))
#wait.until(EC.presence_of_element_located((By.XPATH,'//*[@id="qxiRSnlh"]'))) 
wait.until(EC.presence_of_element_located((By.XPATH,'//*[text()="Employee Distribution by Location"]')))


#driver.find_element(By.XPATH,'//*[@id="app"]/div[1]/div[1]/aside/nav/div[2]/ul/li[1]/a/span').click()
#driver.find_element(By.XPATH,'//*[text()="Admin"]').click()
driver.find_element(By.LINK_TEXT,'PIM').click()
wait.until(EC.visibility_of_element_located((By.XPATH,"//button[contains(.,'Add')]"))).click()

pim_add_employee_first_name = wait.until(EC.visibility_of_element_located((By.NAME,'firstName')))
pim_add_employee_first_name.send_keys('sam')

pim_add_employee_middel_name = driver.find_element(By.NAME,'middleName')
pim_add_employee_middel_name.send_keys('lex')

pim_add_employee_last_name = driver.find_element(By.NAME,'lastName')
pim_add_employee_last_name.send_keys('nam')

pim_add_employee_id = driver.find_element(By.XPATH,"//label[text()='Employee Id']/ancestor::div[@class='oxd-input-group oxd-input-field-bottom-space']//input")
#pim_add_employee_id.clear()
pim_add_employee_id.send_keys(Keys.CONTROL + "a")  # Select all text
pim_add_employee_id.send_keys(Keys.DELETE)         # Delete
pim_add_employee_id.send_keys('3945')

pim_add_employee_image = driver.find_element(By.XPATH,'//*[@type="file"]')
pim_add_employee_image.send_keys('C:/Users/XRIG/Downloads/H8HpjsI.png')

pim_create_login_checkbox = driver.find_element(By.XPATH,'//input[@type="checkbox"]')
driver.execute_script("arguments[0].click();",pim_create_login_checkbox)

pim_create_login_username = driver.find_element(By.XPATH,"//label[text()='Username']/ancestor::div[@class='oxd-input-group oxd-input-field-bottom-space']//input")
pim_create_login_username.send_keys("lookup")

pim_create_login_password = driver.find_element(By.XPATH,'(//input[@type="password"])[1]')
pim_create_login_password.send_keys('namannaman1')

pim_create_login_confirm_password = driver.find_element(By.XPATH,'(//input[@type="password"])[2]')
pim_create_login_confirm_password.send_keys('namannaman1')

#pim_employee_data_save = driver.find_element(By.XPATH,submit_button).click()
submit_form(driver)

admin_click = driver.find_element(By.LINK_TEXT,'Admin').click()


admin_serch_system_username = wait.until(EC.visibility_of_element_located((By.XPATH,"//label[text()='Username']/ancestor::div[@class='oxd-input-group oxd-input-field-bottom-space']//input")))
admin_serch_system_username.send_keys('lookup')
#driver.find_element(By.XPATH,submit_button).click()
submit_form(driver)

time.sleep(10)
driver.quit()