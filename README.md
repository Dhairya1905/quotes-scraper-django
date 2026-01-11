# Quotes Scraper Project

A Python web scraping project that scrapes quotes from [quotes.toscrape.com](https://quotes.toscrape.com/), stores them in CSV and SQLite database, and displays them in a Django web application.

## Project Overview

This project includes:
- **Web Scraper**: Scrapes quotes, authors, tags, and author profile URLs from multiple pages
- **CSV Export**: Saves scraped data to CSV file
- **SQLite Database**: Stores scraped data in SQLite database with duplicate prevention
- **Django Web Application**: Displays all scraped quotes in a clean, modern UI

## Features

- ✅ Scrapes data from 10+ pages (pagination support)
- ✅ Extracts: quote text, author name, tags, and author profile URL
- ✅ Saves data to CSV file with proper formatting
- ✅ Stores data in SQLite database with unique constraints
- ✅ Prevents duplicate entries when script is run multiple times
- ✅ Django web application with responsive, modern UI
- ✅ Clean and modular code structure

## Project Structure

```
quotes_scraper_project/
├── scraper.py              # Main web scraping script
├── quotes.csv              # Generated CSV file (after running scraper)
├── quotes.db               # SQLite database file (after running scraper)
├── requirements.txt        # Python dependencies
├── manage.py              # Django management script
├── README.md              # This file
├── quotes_app/            # Django application
│   ├── models.py          # Quote model
│   ├── views.py           # Views for displaying quotes
│   ├── urls.py            # URL routing
│   ├── admin.py           # Admin configuration
│   ├── templates/         # HTML templates
│   └── management/        # Management commands
│       └── commands/
│           └── import_quotes.py  # Command to import CSV to Django DB
└── quotes_project/        # Django project settings
    ├── settings.py        # Django settings
    └── urls.py            # Main URL configuration
```

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation

### 1. Clone or Navigate to the Project Directory

```bash
cd quotes_scraper_project
```

### 2. Create Virtual Environment (Recommended)

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `requests` - For making HTTP requests
- `beautifulsoup4` - For parsing HTML
- `Django` - Web framework
- `lxml` - HTML parser backend

## Usage

### Step 1: Run the Web Scraper

First, run the scraper to collect data from the website:

```bash
python scraper.py
```

This will:
- Scrape quotes from at least 10 pages
- Save data to `quotes.csv`
- Store data in `quotes.db` SQLite database
- Print progress and summary information

**Expected Output:**
```
Starting to scrape from https://quotes.toscrape.com/
Scraped 10 quotes from page 1
Scraped 10 quotes from page 2
...
Total quotes scraped: 100
Data saved to quotes.csv
Database saved to quotes.db
Inserted: 100 quotes, Skipped (duplicates): 0 quotes

Scraping completed successfully!
```

### Step 2: Set Up Django Database

Run Django migrations to create the database schema:

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Import Data into Django Database

Import the scraped CSV data into Django's database:

```bash
python manage.py import_quotes quotes.csv
```

**Expected Output:**
```
Successfully imported 100 quotes. Skipped 0 duplicates/existing entries.
```

### Step 4: Run Django Development Server

Start the Django development server:

```bash
python manage.py runserver
```

**Expected Output:**
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

### Step 5: View the Web Application

Open your web browser and navigate to:
```
http://127.0.0.1:8000/
```

You should see a beautiful web page displaying all the scraped quotes with:
- Quote text
- Author name
- Tags (as badges)
- Author profile links

## Running the Scraper Multiple Times

The scraper and database are designed to handle multiple runs:
- **SQLite Database**: Uses `INSERT OR IGNORE` with unique constraint on quote text to prevent duplicates
- **Django Database**: The import command uses `get_or_create()` to prevent duplicate entries

You can safely run the scraper multiple times without creating duplicate entries.

## Admin Interface

Django admin interface is available for viewing and managing quotes:

1. Create a superuser (first time only):
```bash
python manage.py createsuperuser
```

2. Start the server and visit:
```
http://127.0.0.1:8000/admin/
```

## Data Fields

The scraped data includes:

- **quote**: The full quote text
- **author**: Name of the quote author
- **tags**: Comma-separated list of tags associated with the quote
- **author_profile**: URL to the author's profile page

## CSV File Format

The generated CSV file (`quotes.csv`) has the following columns:

```
quote,author,tags,author_profile
"Quote text here","Author Name","tag1, tag2, tag3","https://quotes.toscrape.com/author/Author-Name/"
```

## Database Schema

### SQLite Database (`quotes.db`)

Table: `quotes`
- `id` (INTEGER PRIMARY KEY)
- `quote` (TEXT UNIQUE)
- `author` (TEXT)
- `tags` (TEXT)
- `author_profile` (TEXT)

### Django Database (`quotes.db`)

Model: `Quote`
- `id` (AutoField)
- `quote` (TextField, unique)
- `author` (CharField)
- `tags` (TextField)
- `author_profile` (URLField)
- `created_at` (DateTimeField)
- `updated_at` (DateTimeField)

## Troubleshooting

### Issue: ModuleNotFoundError

**Solution**: Make sure you've activated the virtual environment and installed all dependencies:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Issue: No quotes displayed on the web page

**Solution**: Make sure you've:
1. Run the scraper to generate `quotes.csv`
2. Run migrations: `python manage.py makemigrations && python manage.py migrate`
3. Imported the CSV: `python manage.py import_quotes quotes.csv`

### Issue: Port 8000 already in use

**Solution**: Use a different port:
```bash
python manage.py runserver 8080
```

Then access the application at `http://127.0.0.1:8080/`

### Issue: Database locked error

**Solution**: Make sure no other process is using the database file. Close any other programs that might be accessing `quotes.db`.

## Code Quality

- Clean, modular code structure
- Error handling for network requests
- Duplicate prevention in database
- Responsive web design
- Well-documented code with comments
- Follows Django best practices

## Notes

- The scraper includes a small delay (0.5 seconds) between requests to be polite to the server
- The website typically has 10 pages with 10 quotes each (100 total quotes)
- Author profile URLs are relative URLs that are converted to absolute URLs
- Tags are stored as comma-separated strings in the database

## License

This project is created for educational purposes as part of a web scraping assignment.

## Author

Created as part of Python Web Scraping Assignment
