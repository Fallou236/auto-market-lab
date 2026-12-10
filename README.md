# Auto Market Lab

Final project of the Data Collection course: web scraping, data cleaning and a Streamlit application
built on car listings from two Senegalese websites.

**Author:** Fallou Diouck

| Source | Pages | Variables |
|---|---|---|
| [Dakar-Auto](https://dakar-auto.com/senegal/voitures-4?&page=1) | 1 to the last page | brand, model, year, condition, price, mileage, transmission, fuel, owner, image url, category |
| [Gaaraas](https://www.gaaraas.com/fr/users/dakar-auto?page=1) | 1 to 100 | brand, model, year, price, mileage, gearbox, region |

## What the app does

- **Scrape listings**: choose a site and a range of pages, scrape them, download the result as CSV and save it in the database.
- **Web Scraper raw data**: download the raw, uncleaned exports made with the Web Scraper Chrome extension.
- **Dashboard**: filters (brand, year, price, gearbox), headline numbers and charts on the data cleaned with Selenium.
- **Database**: the tables of the SQLite database, a preview, a download and a read-only SQL query box.
- **Evaluate the app**: links to the evaluation form on KoboToolbox and on Google Forms.

## Repository

```
app.py                      entry point (navigation)
views/                      one file per page of the app
utils/                      config, database, scrapers, styles
.streamlit/config.toml      theme
database/cars.db            SQLite database: tables dakar_auto and gaaraas (clean Selenium data)
data/clean/                 clean data as CSV
data/raw_webscraper/        raw exports of Web Scraper (dakar_auto_webscraper.csv, gaaraas_webscraper.csv)
notebooks/                  scraping and cleaning with Selenium only (one notebook per source, made for Google Colab)
webscraper/                 the two Web Scraper sitemaps (JSON)
forms/                      Kobo form (XLSForm) and Google Apps Script that builds the Google form
```

## Data pipeline

1. `notebooks/01_selenium_dakar_auto.ipynb` and `notebooks/02_selenium_gaaraas.ipynb` scrape every page with Selenium,
   store the raw ads in `cars.db` with `INSERT INTO`, clean them and export the clean tables with `to_sql`.
2. Cleaning rules: duplicates removed, extra characters removed, numbers converted, impossible values set to missing,
   variables with more than 80% of missing values removed, numbers imputed with the mean (|skewness| < 0.5) or the median,
   categories imputed with the mode.
3. The app reads `database/cars.db`. Scrapes started from the app are appended to `dakar_auto_scraped` and `gaaraas_scraped`.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Push this folder to a public GitHub repository.
2. On https://share.streamlit.io, click *Create app*, pick the repository, branch `main` and the file `app.py`.
3. Deploy. Before that, paste the public links of the two forms in `utils/config.py` (`KOBO_URL`, `GOOGLE_FORM_URL`).
