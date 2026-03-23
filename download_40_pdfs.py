import requests
import os
from urllib.parse import urljoin
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

URL = "https://www.cs.tufts.edu/comp/40/calendar/calendar.html"
SAVE_FOLDER = "40_pdfs"

os.makedirs(SAVE_FOLDER, exist_ok=True)

print("Starting browser...")
options = webdriver.ChromeOptions()
options.add_argument("--headless")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

driver.get(URL)
time.sleep(3)
html = driver.page_source
driver.quit()

soup = BeautifulSoup(html, "html.parser")
pdf_links = [
    a["href"] for a in soup.find_all("a", href=True)
    if a["href"].endswith(".pdf")
]

print(f"Found {len(pdf_links)} PDFs")

for pdf_url in pdf_links:
    full_url = urljoin(URL, pdf_url)
    filename = pdf_url.split("/")[-1]
    filepath = os.path.join(SAVE_FOLDER, filename)

    print(f"Downloading: {filename}")
    pdf_data = requests.get(full_url).content
    with open(filepath, "wb") as f:
        f.write(pdf_data)

print(f"Done! PDFs saved to '{SAVE_FOLDER}' folder")