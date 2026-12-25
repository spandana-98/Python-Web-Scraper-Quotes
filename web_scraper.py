import requests
from bs4 import BeautifulSoup
import json

print("===== WEB SCRAPER =====")

url = "https://quotes.toscrape.com/"

try:
    # Send request to website
    response = requests.get(url, timeout=15)

    # Check website response
    response.raise_for_status()

    # Read HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all quotes
    quotes = soup.find_all("div", class_="quote")

    data = []

    print("\n===== EXTRACTED QUOTES =====\n")

    for i, quote in enumerate(quotes, start=1):

        text = quote.find("span", class_="text").get_text(strip=True)
        author = quote.find("small", class_="author").get_text(strip=True)

        print(i, text)
        print("Author:", author)
        print()

        data.append({
            "quote": text,
            "author": author
        })

    # Save data into TXT file
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for item in data:
            file.write(item["quote"] + "\n")
            file.write("Author: " + item["author"] + "\n\n")

    # Save data into JSON file
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print("Total quotes collected:", len(data))
    print("Quotes saved successfully!")

except requests.exceptions.RequestException as e:
    print("Website connection error:", e)

except Exception as e:
    print("An error occurred:", e)