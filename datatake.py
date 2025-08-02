from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

driver = webdriver.Chrome()
query = "Marketing Jobs"
file = 0

# Create output folder if it doesn't exist
os.makedirs("data", exist_ok=True)

for page in range(1, 21):  # Pages 1 to 21
    url = f"https://www.naukri.com/{query.replace(' ', '-')}-jobs-{page}?k={query}&pageNo={page}&src=discovery_trendingWdgt_homepage_srch"

    print(f"\nScraping Page {page}:\n{url}")
    driver.get(url)
    
    time.sleep(3)  # Wait for the page to load

    # Use CSS selector instead of CLASS_NAME with multiple class names
    products = driver.find_elements(By.CSS_SELECTOR, ".cust-job-tuple.layout-wrapper.lay-2.sjw__tuple")
    print(f"Found {len(products)} job listings")

    for product in products:
        html = product.get_attribute("outerHTML")
        with open(f"data/{query.replace(' ', '_')}_{file}.html", "w", encoding="utf-8") as f:
            f.write(html)
        file += 1

driver.quit()
