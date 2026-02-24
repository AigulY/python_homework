from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import pandas as pd
import os
import time
import re

# used the owasp Top 10 2025 page as owasp project page did not show the A01 - A10 items, list was empty
URL = "https://owasp.org/Top10/2025/"

def main():
    service = Service(ChromeDriverManager().install())

    options = Options()
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(service=service, options=options)

    try:
        driver.get(URL)

        wait = WebDriverWait(driver, 20)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        time.sleep(2)

        all_links = driver.find_elements(By.XPATH, "//main//a")

        results = []
        seen_codes = set()

        for a in all_links:
            text = (a.text or "").strip()
            href = (a.get_attribute("href") or "").strip()

            m = re.match(r"^(A(0[1-9]|10))\b", text)
            if not m:
                continue
            if not href:
                continue

            code = m.group(1)
            if code in seen_codes:
                continue
            seen_codes.add(code)

            results.append({"Title": text, "Link": href})

            if len(results) == 10:
                break

        # Print out the list to make sure you have the right data.
        print("Top 10 items found:", len(results))
        print(results)

        # write it to a file called owasp_top_10.csv
        df = pd.DataFrame(results)
        base_dir = os.path.dirname(__file__)
        csv_path = os.path.join(base_dir, "owasp_top_10.csv")
        df.to_csv(csv_path, index=False)

        print(f"\nSaved CSV to: {csv_path}")

    finally:
        driver.quit()

if __name__ == "__main__":
    main()