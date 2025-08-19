🛒 Jumia Rice Price Scraper

A simple Python web scraper that collects rice product listings and prices from Jumia Nigeria
 and stores them in a CSV file for analysis.

📌 Features

Scrapes rice product names and prices from Jumia.

Saves results with timestamps into a CSV file (rice_prices.csv).

Automatically appends new data without overwriting existing records.

Can be scheduled (via cron or Windows Task Scheduler) to track rice price trends over time.

🛠️ Tech Stack

Python 3.x

Requests
 – for sending HTTP requests

BeautifulSoup4
 – for parsing HTML

Pandas
 – for handling and saving data

📂 Project Structure
.
├── jumia_scraper.py     # Main scraper script
├── rice_prices.csv      # Output file storing scraped data
└── README.md            # Project documentation

🚀 Usage
1. Clone the repository
git clone https://github.com/yourusername/jumia-rice-scraper.git
cd jumia-rice-scraper

2. Install dependencies
pip install -r requirements.txt


requirements.txt should contain:

requests
beautifulsoup4
pandas

3. Run the scraper
python jumia_scraper.py


The script will scrape rice products from Jumia and append them to rice_prices.csv.

📊 Example Output (CSV)
name	price	date
Mama Gold Rice 50kg	₦45,000	2025-08-19 13:40
Caprice Premium Parboiled Rice 25kg	₦25,500	2025-08-19 13:40
Royal Stallion Rice 10kg	₦12,800	2025-08-19 13:40
⚠️ Notes

Jumia’s site structure may change, breaking the scraper. You may need to update the CSS selectors (article.prd, h3.name, div.prc).

Be mindful of scraping frequency to avoid being blocked.

Data is for educational purposes only.

📈 Future Improvements

Add support for scraping multiple categories (not just rice).

Store data in a database (e.g., SQLite/PostgreSQL) instead of CSV.

Build a dashboard to visualize rice price trends over time.

📜 License

This project is open-source and available under the MIT License.
