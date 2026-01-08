# Quotes Scraper & Viewer - College Assignment

This project consists of a Python-based web scraper and a Django-based web application to view the scraped data.

## Project Structure
- `scraping.ipynb`: Jupyter Notebook containing the scraping logic.
- `quotes.csv`: Scraped data in CSV format.
- `quotes.xlsx`: Scraped data in Excel format.
- `quotes.db`: Scraped data in SQLite database.
- `quote_viewer/`: Django project directory.
- `core/`: Django app for the viewer.
- `venv/`: Virtual environment (to be created).

## Setup Instructions

### 1. Create and Activate Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
```

### 2. Install Dependencies
```bash
pip install requests beautifulsoup4 pandas openpyxl notebook Django
```

### 3. Run the Scraper
You can run the Jupyter Notebook to scrape the data. The script scrapes 10 pages from [https://quotes.toscrape.com/](https://quotes.toscrape.com/) and saves the results to CSV, Excel, and SQLite.

To run it via command line:
```bash
jupyter nbconvert --to notebook --execute scraping.ipynb
```

### 4. Run the Web Application
The web application reads data from `quotes.xlsx` and displays it.

```bash
# Optional: run migrations
python manage.py migrate

# Start the server
python manage.py run_server
```
Visit `http://127.0.0.1:8000/` to view the data.

## Features
- **Programmatic Scraping**: Uses `requests` and `BeautifulSoup4`.
- **Pagination**: Scrapes 10 pages automatically.
- **Multiple Formats**: Data saved to CSV, Excel, and SQLite.
- **Django Integration**: Simple interface to view the scraped Excel data.
- **Database Schema**: SQLite database handles duplicate entries using UNIQUE constraints.
