import requests
from bs4 import BeautifulSoup

def scrape_news_headlines():
    # URL of the news website you want to scrape
    url = "https://www.bbc.com/news"  # You can change this to any news site

    # Set headers to avoid blocking (User-Agent is important)
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    # Send GET request
    response = requests.get(url, headers=headers)

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []

    # Extract headlines - usually in <h2> or <h3> tags
    for tag in soup.find_all(["h2", "h3"]):
        text = tag.get_text(strip=True)
        if text and len(text) > 15:  # filter short/noise text
            headlines.append(text)

    return headlines


def save_to_file(headlines, filename="headlines.txt"):
    with open(filename, "w", encoding="utf-8") as file:
        for line in headlines:
            file.write(line + "\n")
    print(f"Saved {len(headlines)} headlines to {filename}")


if __name__ == "__main__":
    headlines = scrape_news_headlines()
    save_to_file(headlines)
