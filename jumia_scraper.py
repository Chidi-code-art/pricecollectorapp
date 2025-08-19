import requests #for http requests
from bs4 import BeautifulSoup #popular Python package used for web scraping.
import pandas as pd #pandas for dataframe
from datetime import datetime 

# URL for rice search on Jumia
url = "https://www.jumia.com.ng/catalog/?q=rice"

headers = {
    "User-Agent": "Mozilla/5.0" #fake browser identity so that the script can successfully access websites without being blocked or rejected.
}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

# Find all product cards
products = soup.select("article.prd")

# Collect data
data = []
for product in products:
    name = product.select_one("h3.name")
    price = product.select_one("div.prc")

    if name and price:
        data.append({
            "name": name.text.strip(),
            "price": price.text.strip(),
            "date": datetime.now().strftime("%Y-%m-%d %H:%M")
        })

# Convert to DataFrame
df = pd.DataFrame(data)

# Save to CSV (append mode)
df.to_csv("rice_prices.csv", mode="a", index=False, header=not pd.io.common.file_exists("rice_prices.csv"))

print(f" {len(data)} rice products scraped and saved.")
