import sys
from datetime import datetime

import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"
OUTPUT_FILE = "headlines.txt"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
    )
}

def fetch_html(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()  # raises an error for 4xx/5xx responses
        return response.text
    except requests.exceptions.RequestException as error:
        print(f"Could not fetch the page: {error}")
        sys.exit(1)


def extract_headlines(html):
    soup = BeautifulSoup(html, "html.parser")

    tags = soup.find_all("h2")

    headlines = []
    for tag in tags:
        text = tag.get_text(strip=True)
        if text and text not in headlines: 
            headlines.append(text)
    return headlines


def save_headlines(headlines, filename):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(f"Top Headlines - scraped on {datetime.now():%d %b %Y, %H:%M}\n")
        file.write(f"Source: {URL}\n")
        file.write("=" * 60 + "\n\n")
        for number, headline in enumerate(headlines, start=1):
            file.write(f"{number}. {headline}\n")


def main():
    html = fetch_html(URL)
    headlines = extract_headlines(html)

    if not headlines:
        print("No headlines found. The site layout may use different tags.")
        sys.exit(1)

    save_headlines(headlines, OUTPUT_FILE)
    print(f"Saved {len(headlines)} headlines to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()