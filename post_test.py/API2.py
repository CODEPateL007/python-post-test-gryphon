import requests
from bs4 import BeautifulSoup
import json

url = "http://quotes.toscrape.com"

try:
    response = requests.get(url)
    response.raise_for_status() # Check for HTTP errors
    
    soup = BeautifulSoup(response.text, 'html.parser')
    quotes_data = soup.find_all('div', class_='quote')
    
    scraped_quotes = []
    
    print("--- Quotes by Albert Einstein ---")
    for q in quotes_data:
        text = q.find('span', class_='text').text
        author = q.find('small', class_='author').text
        
        # Save to list for JSON export
        scraped_quotes.append({"quote": text, "author": author})
        
        # Print only if author is Albert Einstein
        if author == "Albert Einstein":
            print(f"{text}")
            
    # Save ALL quotes to 'quotes.json'
    with open("quotes.json", "w") as file:
        json.dump(scraped_quotes, file, indent=4)
        
    print(f"\nTotal number of quotes scraped: {len(scraped_quotes)}")

except requests.exceptions.RequestException as e:
    print(f"Failed to load website: {e}")
except Exception as e:
    print(f"An error occurred: {e}")