import requests, csv
from bs4 import BeautifulSoup

base = "https://quotes.toscrape.com"
url = base + "/"

data = []

while url:
    response = requests.get(url)
    soup = BeautifulSoup(response.content, "html.parser")
    for quote in soup.find_all("div", class_="quote"):
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author").text
        data.append((text, author))

    next_btn = soup.find("li", class_="next")
    if next_btn:
        href = next_btn.find("a")["href"]
        url = base + href
    else:
        url = None

with open("quotes.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["text", "author"])
    writer.writerows(data)

print("Done!")
