from lxml import html
import requests
import pandas as pd


class NewsScraper:
    def __init__(self):
        self.news_data = []

    def scrape_bbc_news(self):
        """Scrape BBC News headlines"""
        url = "https://www.bbc.com/news"
        response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
        tree = html.fromstring(response.content)

        # Extract headlines using XPath
        headlines = tree.xpath('//h3[contains(@class, "gs-c-promo-heading")]/text()')
        links = tree.xpath('//a[contains(@class, "gs-c-promo-heading")]/@href')

        for headline, link in zip(headlines, links):
            if not link.startswith('http'):
                link = f"https://www.bbc.com{link}"
            self.news_data.append({
                'source': 'BBC',
                'title': headline.strip(),
                'url': link
            })

    def scrape_reuters_news(self):
        """Scrape Reuters headlines"""
        url = "https://www.reuters.com"
        response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
        tree = html.fromstring(response.content)

        # Different XPath for Reuters
        headlines = tree.xpath('//a[contains(@data-testid, "Heading")]/text()')
        links = tree.xpath('//a[contains(@data-testid, "Heading")]/@href')

        for headline, link in zip(headlines, links):
            self.news_data.append({
                'source': 'Reuters',
                'title': headline.strip(),
                'url': f"https://www.reuters.com{link}"
            })

    def save_to_csv(self, filename="news_data.csv"):
        """Save scraped data to CSV"""
        df = pd.DataFrame(self.news_data)
        df.to_csv(filename, index=False)
        print(f"Saved {len(self.news_data)} news items to {filename}")


# Usage
if __name__ == "__main__":
    scraper = NewsScraper()
    scraper.scrape_bbc_news()
    scraper.scrape_reuters_news()
    scraper.save_to_csv()

    # Print first 5 headlines
    for idx, news in enumerate(scraper.news_data[:5], 1):
        print(f"{idx}. [{news['source']}] {news['title']}")
        print(f"{news['url']}\n",news.csv, index=False)