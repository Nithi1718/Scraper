import requests
from bs4 import BeautifulSoup
import pandas as pd


def scrape_bbc_news():
    # URL to scrape
    url = "https://www.bbc.com/news"

    try:
        # Send HTTP request
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Raise an error for bad status codes

        # Parse HTML content
        soup = BeautifulSoup(response.text, 'html.parser')

        # Find all news headlines
        headlines = []
        for article in soup.find_all('div', {'class': 'gs-c-promo'}):
            headline = article.find('h3')
            if headline:
                title = headline.text.strip()
                link = article.find('a')['href']
                if not link.startswith('http'):
                    link = 'https://www.bbc.com' + link
                headlines.append({
                    'title': title,
                    'link': link
                })

        # Convert to DataFrame and save as CSV
        df = pd.DataFrame(headlines)
        df.to_csv('bbc_news_headlines.csv', index=False)
        print(f"Scraped {len(headlines)} headlines. Saved to bbc_news_headlines.csv")

        return headlines

    except requests.exceptions.RequestException as e:
        print(f"Error fetching the page: {e}")
        return []


# Run the scraper
scraped_data = scrape_bbc_news()

# Display first 5 headlines
for i, item in enumerate(scraped_data[:5], 1):
    print(f"{i}. {item['title']}")
    print(f"   {item['link']}\n")