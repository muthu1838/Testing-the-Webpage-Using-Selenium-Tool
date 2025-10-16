from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def test_website_title(url, expected_title):
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    try:
        driver.get(url)
        actual_title = driver.title
        if actual_title == expected_title:
            print(f"Title matches: {actual_title}")
        else:
            print(f"Title does not match. Actual: {actual_title}, Expected: {expected_title}")

    finally:
        driver.quit()

url = "http://localhost/tourism/admin/login.php"
expected_title = "Four Seasons Tourism"
test_website_title(url, expected_title)
