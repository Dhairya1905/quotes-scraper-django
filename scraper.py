"""
Web Scraper for quotes.toscrape.com
Scrapes quotes, authors, tags, and author profile URLs from multiple pages.
"""

import requests
from bs4 import BeautifulSoup
import csv
import sqlite3
import time
from urllib.parse import urljoin


class QuotesScraper:
    def __init__(self, base_url="https://quotes.toscrape.com/", min_pages=10):
        self.base_url = base_url
        self.min_pages = min_pages
        self.quotes_data = []

    def scrape_page(self, page_num):
        """Scrape a single page and return quotes data."""
        url = f"{self.base_url}page/{page_num}/"

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")
            quotes = soup.find_all("div", class_="quote")

            # If no quotes found, we've reached the last page
            if not quotes:
                return False

            page_quotes = []
            for quote in quotes:
                try:
                    # Extract quote text
                    quote_text_elem = quote.find("span", class_="text")
                    quote_text = (
                        quote_text_elem.get_text(strip=True) if quote_text_elem else ""
                    )

                    # Extract author name
                    author_elem = quote.find("small", class_="author")
                    author = author_elem.get_text(strip=True) if author_elem else ""

                    # Extract tags
                    tags_elem = quote.find_all("a", class_="tag")
                    tags = [tag.get_text(strip=True) for tag in tags_elem]
                    tags_str = ", ".join(tags)

                    # Extract author profile URL
                    author_link = quote.find("a")
                    author_profile = ""
                    if author_link and author_link.get("href"):
                        author_profile = urljoin(self.base_url, author_link["href"])

                    page_quotes.append(
                        {
                            "quote": quote_text,
                            "author": author,
                            "tags": tags_str,
                            "author_profile": author_profile,
                        }
                    )

                except Exception as e:
                    print(f"Error extracting quote: {e}")
                    continue

            self.quotes_data.extend(page_quotes)
            print(f"Scraped {len(page_quotes)} quotes from page {page_num}")
            return True

        except requests.exceptions.RequestException as e:
            print(f"Error fetching page {page_num}: {e}")
            return False

    def scrape_all_pages(self):
        """Scrape all pages until minimum pages requirement is met or no more pages."""
        print(f"Starting to scrape from {self.base_url}")

        page_num = 1
        while page_num <= self.min_pages:
            success = self.scrape_page(page_num)
            if not success:
                print(f"No more pages found. Stopped at page {page_num - 1}")
                break

            page_num += 1
            # Be polite - add a small delay between requests
            time.sleep(0.5)

        print(f"\nTotal quotes scraped: {len(self.quotes_data)}")
        return self.quotes_data

    def save_to_csv(self, filename="quotes.csv"):
        """Save scraped data to CSV file."""
        if not self.quotes_data:
            print("No data to save to CSV.")
            return

        with open(filename, "w", newline="", encoding="utf-8") as csvfile:
            fieldnames = ["quote", "author", "tags", "author_profile"]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()

            for quote in self.quotes_data:
                writer.writerow(quote)

        print(f"Data saved to {filename}")

    def save_to_database(self, db_filename="quotes.db"):
        """Save scraped data to SQLite database with duplicate prevention."""
        if not self.quotes_data:
            print("No data to save to database.")
            return

        conn = sqlite3.connect(db_filename)
        c = conn.cursor()

        # Create table with unique constraint on quote text to prevent duplicates
        c.execute(
            """
            CREATE TABLE IF NOT EXISTS quotes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                quote TEXT UNIQUE NOT NULL,
                author TEXT NOT NULL,
                tags TEXT,
                author_profile TEXT
            )
        """
        )

        # Insert data, ignoring duplicates
        inserted_count = 0
        skipped_count = 0

        for quote_data in self.quotes_data:
            try:
                c.execute(
                    """
                    INSERT OR IGNORE INTO quotes (quote, author, tags, author_profile)
                    VALUES (?, ?, ?, ?)
                """,
                    (
                        quote_data["quote"],
                        quote_data["author"],
                        quote_data["tags"],
                        quote_data["author_profile"],
                    ),
                )

                if c.rowcount > 0:
                    inserted_count += 1
                else:
                    skipped_count += 1

            except sqlite3.IntegrityError:
                skipped_count += 1
                continue

        conn.commit()
        conn.close()

        print(f"Database saved to {db_filename}")
        print(
            f"Inserted: {inserted_count} quotes, Skipped (duplicates): {skipped_count} quotes"
        )


def main():
    """Main function to run the scraper."""
    scraper = QuotesScraper(min_pages=10)

    # Scrape all pages
    scraper.scrape_all_pages()

    # Save to CSV
    scraper.save_to_csv("quotes.csv")

    # Save to SQLite database
    scraper.save_to_database("quotes.db")

    print("\nScraping completed successfully!")


if __name__ == "__main__":
    main()
