
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
from urllib.parse import urljoin

from requests.packages.urllib3.exceptions import InsecureRequestWarning
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

base_url = "https://iotworlds.com/"
article_links = set()
data = []

# -------- جمع الروابط --------
response = requests.get(base_url, verify=False)
soup = BeautifulSoup(response.text, "html.parser")

for a in soup.find_all("a", href=True):
    full_url = urljoin(base_url, a["href"])
    if "iotworlds.com" in full_url and full_url.count("/") > 3:
        article_links.add(full_url)

print("Articles found:", len(article_links))


# -------- استخراج الفقرات --------
for link in article_links:

    if len(data) >= 2000:
        break

    try:
        r = requests.get(link, verify=False)
        soup = BeautifulSoup(r.text, "html.parser")

        title_tag = soup.find("h1")
        title = title_tag.get_text(strip=True) if title_tag else "No Title"

        paragraphs = soup.find_all("p")

        for p in paragraphs:
            text = p.get_text(strip=True)

            if text:
                data.append([title, link, text])

            if len(data) >= 2000:
                break

        print("Processed:", title)
        time.sleep(1)

    except:
        continue


# -------- حفظ الملف --------
df = pd.DataFrame(data, columns=["Title", "Link", "Paragraph"])
df.to_csv("iotworlds_2000_rows.csv", index=False)

print("Finished. Total rows:", len(df))