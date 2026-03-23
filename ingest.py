import requests
import json
import os
from urllib.parse import urljoin
from bs4 import BeautifulSoup
from llmproxy import LLMProxy
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

proxy = LLMProxy()

COURSE_URL = "https://www.cs.tufts.edu/comp/11/schedule/schedule.html"
SESSION_ID = "cs11-rag"
UPLOADED_LOG = "uploaded_files.json"

def load_uploaded():
    if os.path.exists(UPLOADED_LOG):
        with open(UPLOADED_LOG) as f:
            return json.load(f)
    return []

def save_uploaded(uploaded):
    with open(UPLOADED_LOG, "w") as f:
        json.dump(uploaded, f)

def scrape_and_upload_all():
    print("Starting browser...")
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")  # runs without opening a visible browser window
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    print("Fetching course page...")
    driver.get(COURSE_URL)
    time.sleep(3)  # wait for JavaScript to finish loading

    html = driver.page_source
    driver.quit()

    soup = BeautifulSoup(html, "html.parser")

    # Upload the page text itself
    page_text = soup.get_text(separator="\n", strip=True)
    proxy.upload_text(page_text, session_id=SESSION_ID, description="CS11 schedule page")
    print("Uploaded schedule page text")

    # Find and upload all PDFs
    pdf_links = [
        a["href"] for a in soup.find_all("a", href=True)
        if a["href"].endswith(".pdf")
    ]

    print(f"Found {len(pdf_links)} PDFs")

    already_uploaded = load_uploaded()

    for pdf_url in pdf_links:
        if pdf_url in already_uploaded:
            print(f"Skipping, already uploaded: {pdf_url}")
            continue

        full_url = urljoin(COURSE_URL, pdf_url)

        print(f"Downloading: {full_url}")
        pdf_data = requests.get(full_url).content
        filename = pdf_url.split("/")[-1]

        with open(filename, "wb") as f:
            f.write(pdf_data)

        proxy.upload_file(filename, session_id=SESSION_ID, description=filename)
        already_uploaded.append(pdf_url)
        save_uploaded(already_uploaded)
        print(f"Uploaded: {filename}")

    print("Done!")

scrape_and_upload_all()