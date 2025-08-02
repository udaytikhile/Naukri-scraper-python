# Naukri Job Scraper

This project extracts job listings from saved Naukri.com HTML pages using Python,BeautifulSoup and selenium .

## 📂 Features

- Parses job details like:
  - ✅ Job Title
  - ✅ Company Name
  - ✅ Location
  - ✅ Last Updated Date
  - ✅ Direct Job Link
- Works with multiple HTML files stored in a `/data` folder
- Exports data to:
  - `CSV` (naukri_marketing_jobs.csv)
  - `Excel` (naukri_marketing_jobs.xlsx)
  - `JSON` (naukri_marketing_jobs.json)

## 📦 Requirements

- Python 3.x
- `pandas`
- `beautifulsoup4`
- selenium

Install requirements:

```bash
pip install pandas beautifulsoup4 selenium
