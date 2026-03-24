from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
import yaml
import X_path

def submit_form(driver):
    driver.find_element(By.XPATH,X_path.submit_button_xpath).click()

def login(driver , url , username , password):
    driver.get(url)
    wait = WebDriverWait(driver,30)
#user_name_input = driver.find_element(By.NAME,"username")
    user_name_input =wait.until(EC.visibility_of_element_located((By.NAME,"username")))
    user_name_input.send_keys(username)
    user_pass_input = driver.find_element(By.NAME,"password")
    user_pass_input.send_keys(password)

    submit_form(driver)

    wait.until(EC.presence_of_element_located((By.XPATH,X_path.main_page_visibilty_xpath)))

def pim_page_clcik(driver):
    driver.find_element(By.LINK_TEXT,'PIM').click()

def Pim_page_add_button(driver):
    wait = WebDriverWait(driver,30)
    wait.until(EC.visibility_of_element_located((By.XPATH,X_path.emp_add_detils))).click()

def Pim_add_detils(pim_first_name, pim_middel_name, pim_last_name, pim_employee_id,  pim_username, pim_password_1, pim_password_2, pim_image_upload, driver):
    wait = WebDriverWait(driver,30)
    #first name for Pim
    Pim_first_name = wait.until(EC.visibility_of_element_located((By.NAME,'firstName')))
    Pim_first_name.send_keys(pim_first_name)

    #mid name for pim
    Pim_middel_name = driver.find_element(By.NAME,'middleName')
    Pim_middel_name.send_keys(pim_middel_name)

    #last name for Pim
    Pim_last_name = driver.find_element(By.NAME,'lastName')
    Pim_last_name.send_keys(pim_last_name)

    #EMP_ID for Pim
    Pim_add_employee_id =  driver.find_element(By.XPATH,X_path.emp_id_for_pim)
    Pim_add_employee_id.send_keys(Keys.CONTROL + "a")  # Select all text
    Pim_add_employee_id.send_keys(Keys.DELETE)         # Delete
    Pim_add_employee_id.send_keys(pim_employee_id)

    #Image_update
    Pim_image_upload = driver.find_element(By.XPATH,X_path.image_upload)
    Pim_image_upload.send_keys(pim_image_upload)

    #Check_box_click
    pim_create_login_checkbox = driver.find_element(By.XPATH,X_path.Check_box_click)
    driver.execute_script("arguments[0].click();",pim_create_login_checkbox)

    #pim_user_name
    pim_create_login_username = driver.find_element(By.XPATH,X_path.pim_user_name)
    pim_create_login_username.send_keys(pim_username)

    #pim_password
    if pim_password_1 == pim_password_2:
        pim_create_login_password = driver.find_element(By.XPATH,X_path.pim_Xpath_password_1)
        pim_create_login_password.send_keys(pim_password_1)
        pim_create_login_confirm_password = driver.find_element(By.XPATH,X_path.pim__Xpath_password_2)
        pim_create_login_confirm_password.send_keys(pim_password_2)

    else: print("password are different")
    
def admin_page_click(driver):
    driver.find_element(By.LINK_TEXT,'Admin').click()

def ser_user_detils(driver, pim_username):
    wait = WebDriverWait(driver,30)
    admin_serch_system_username = wait.until(EC.visibility_of_element_located((By.XPATH,X_path.pim_username_search)))
    admin_serch_system_username.send_keys(pim_username)


    


if __name__ == '__main__':
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    page_and_login_detils = {}
    with open('config.yaml','r') as file:
        page_and_login_detils = yaml.safe_load(file)
    url = page_and_login_detils.get('url')
    username = page_and_login_detils.get('username')
    password = page_and_login_detils.get('password') 
    pim_first_name = page_and_login_detils.get('pim_first_name')
    pim_middel_name = page_and_login_detils.get('pim_middel_name')
    pim_last_name = page_and_login_detils.get('pim_last_name')
    pim_employee_id = page_and_login_detils.get('pim_employee_id')
    pim_username = page_and_login_detils.get('pim_username')
    pim_password_1 = page_and_login_detils.get('pim_password_1')
    pim_password_2 = page_and_login_detils.get('pim_password_2')
    pim_image_upload = page_and_login_detils.get('pim_image_upload')
    login(driver , url , username , password )
    pim_page_clcik(driver)
    Pim_page_add_button(driver)
    Pim_add_detils(pim_first_name, pim_middel_name, pim_last_name, pim_employee_id,  pim_username, pim_password_1, pim_password_2, pim_image_upload, driver)
    submit_form(driver)
    admin_page_click(driver)
    ser_user_detils(driver, pim_username)
    submit_form(driver)



    time.sleep(5)
    driver.quit()
    
