from selenium import webdriver
from selenium.webdriver.common.keys import Keys

# Step 1: Create a Chrome browser instance
driver = webdriver.Chrome()

# Step 2: Open Google
driver.get("https://www.google.com")

# Step 3: Find the search box by its name attribute
search_box = driver.find_element("name", "q")

# Step 4: Type text into the search box
search_box.send_keys("Python Selenium example")
search_box.send_keys(Keys.RETURN)  # Press Enter

# Step 5: Print the page title
print("Page title is:", driver.title)

# Step 6: Close the browser
driver.quit()
