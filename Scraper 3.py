import requests
from bs4 import BeautifulSoup

# Add headers to avoid being blocked
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

page_url = "https://dir.indiamart.com/impcat/newspaper-waste.html"

try:
    # Add headers and timeout
    page = requests.get(page_url, headers=headers, timeout=10)
    page.raise_for_status()  # Raises an HTTPError for bad responses

    soup = BeautifulSoup(page.content, 'html.parser')

    print(f"Successfully scraped {page_url}")
    print("Found links:")
    print("-" * 50)

    # Find all links and filter out None values
    links_found = 0
    for link in soup.find_all("a"):
        href = link.get("href")  # Fixed: "herf" -> "href"
        if href:  # Only print non-None links
            print(href)
            links_found += 1

    print("-" * 50)
    print(f"Total links found: {links_found}")

except requests.exceptions.RequestException as e:
    print(f"Error fetching the page: {e}")
except Exception as e:
    print(f"An error occurred: {e}")