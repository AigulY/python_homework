from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import pandas as pd
import os
import json
import time

URL = "https://durhamcounty.bibliocommons.com/v2/search?query=learning%20spanish&searchType=smart"

RESULT_LI_TAG = "li"
RESULT_LI_CLASS = "cp-search-result-item"

TITLE_CLASS = "title-content"
AUTHOR_CLASS = "author-link"
FORMAT_YEAR_CONTAINER_CLASS = "cp-manifestation-list"
FORMAT_YEAR_SPAN_CLASS = "display-info-primary"

def main():
    service = Service(ChromeDriverManager().install())

    options = Options()
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--start-maximized")

    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36"
    )

    driver = webdriver.Chrome(service=service, options=options)

    try:
        loaded = False
        for attempt in range(1, 4):
            try:
                driver.get(URL)
                time.sleep(4)  # pause

                wait = WebDriverWait(driver, 20)
                wait.until(EC.presence_of_all_elements_located((By.TAG_NAME, RESULT_LI_TAG)))
                loaded = True
                break
            except Exception as e:
                print(f"DEBUG: Load attempt {attempt} failed: {e}")
                time.sleep(6)

        if not loaded:
            print("ERROR: Could not load the page after 3 attempts.")
            return

        # Find all the li elements in that page for the search list results.
        all_li = driver.find_elements(By.TAG_NAME, RESULT_LI_TAG)
        result_items = [li for li in all_li if RESULT_LI_CLASS in (li.get_attribute("class") or "")]

        print("DEBUG: Total <li> elements on page:", len(all_li))
        print("DEBUG: Result <li> items found:", len(result_items))

        results = []

        for idx, li in enumerate(result_items, start=1):
            # Title
            title_text = ""
            title_elems = li.find_elements(By.CLASS_NAME, TITLE_CLASS)
            if title_elems:
                try:
                    title_text = (title_elems[0].text or "").strip()
                except Exception:
                    title_text = ""

            # Author
            author_elems = li.find_elements(By.CLASS_NAME, AUTHOR_CLASS)
            authors = []
            for a in author_elems:
                try:
                    txt = (a.text or "").strip()
                    if txt:
                        authors.append(txt)
                except Exception:
                    continue
            author_text = "; ".join(authors)

            # Format-Year
            format_year_text = ""
            container_elems = li.find_elements(By.CLASS_NAME, FORMAT_YEAR_CONTAINER_CLASS)
            if container_elems:
                span_elems = container_elems[0].find_elements(By.CLASS_NAME, FORMAT_YEAR_SPAN_CLASS)
                if span_elems:
                    try:
                        format_year_text = (span_elems[0].text or "").strip()
                    except Exception:
                        format_year_text = ""

            results.append({
                "Title": title_text,
                "Author": author_text,
                "Format-Year": format_year_text
            })

        df = pd.DataFrame(results)
        print("\nDataFrame:\n")
        print(df)
        
        # Task 4: Write out the Data
        base_dir = os.path.dirname(__file__)
        csv_path = os.path.join(base_dir, "get_books.csv")
        json_path = os.path.join(base_dir, "get_books.json")

        df.to_csv(csv_path, index=False)
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=2)

        print(f"\nSaved CSV to: {csv_path}")
        print(f"Saved JSON to: {json_path}")

    finally:
        driver.quit()

if __name__ == "__main__":
    main()