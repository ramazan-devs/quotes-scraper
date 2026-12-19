# quotes-scraper
Python scraper for quotes.toscrape.com, saves data to CSV

## What can it do
Goes through the site pages, collects information (quotes, authors), saves them into CSV file

## Installation
pip install requests beautifulsoup4

## Usage
python quotes_to_scrape.py

## Result
File quotes.csv, 100 quotes, 2 columns (text, author)
The Delimiter is ';', so file correctly opens in Russian locale

