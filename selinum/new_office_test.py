from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def open_browser():
    options = Options()
    options.add_argument("--start-maximized")
    options.accept_insecure_certs = True

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    return driver

def open_url(driver):
    driver.get("https://www.automationtesting.co.uk/")
    print(driver.title)

def Sign_in(driver , wait):
   link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"a[href='loginPortal.html']")))
   driver.execute_script("arguments[0].scrollIntoView({block:'center'});", link)
   link.click()

def login_detils(driver , wait):
    username = wait.until(EC.visibility_of_element_located((By.ID, "login_text")))
    username.send_keys("test")
    password = driver.find_element(By.ID, "login_password")
    password.send_keys("test123")
    driver.find_element(By.ID, "login_btn").click()

    # wait for alert to show
    try:
        # Wait for the alert to appear
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert # Switch focus to the alert
        alert.accept() # Click "OK" on the alert
        print("Alert accepted successfully!")
    except:
        print("No alert appeared.")

def action_page(driver , wait):
    action_link = wait.until(EC.visibility_of_element_located((By.LINK_TEXT, "Actions")))
    action_link.click()
def close_browser(driver):
    driver.quit()

def main():
    driver = open_browser()
    wait = WebDriverWait(driver, 10)
    open_url(driver)
    Sign_in(driver , wait)
    login_detils(driver , wait)
    action_page(driver , wait)
    close_browser(driver)

if __name__ == "__main__":
    main()

