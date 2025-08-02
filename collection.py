from bs4 import BeautifulSoup
import pandas as pd
import os

# Lists to store extracted data
titles = []
companies = []
locations = []
last_updated = []
links = []

# Read each saved HTML file from the "data" folder
for file in os.listdir("data"):
    with open(f"data/{file}", encoding="utf-8") as f:
        html_doc = f.read()

    soup = BeautifulSoup(html_doc, "html.parser")

    job_cards = soup.find_all("div", class_="cust-job-tuple layout-wrapper lay-2 sjw__tuple")

    for job_card in job_cards:
        title_tag = job_card.find("a", class_="title")
        company_tag = job_card.find("a", class_="comp-name mw-25")
        location_tag = job_card.find("span", class_="locWdth")
        update_tag = job_card.find("span", class_="job-post-day")

        if not (title_tag and company_tag and location_tag and update_tag):
            continue

        titles.append(title_tag.text.strip())
        companies.append(company_tag.text.strip())
        locations.append(location_tag.text.strip())
        last_updated.append(update_tag.text.strip())
        links.append(title_tag['href'])

# Create DataFrame
df = pd.DataFrame({
    "Title": titles,
    "Company": companies,
    "Location": locations,
    "Last Updated": last_updated,
    "Link": links
})

# Save as CSV
df.to_csv("naukri_marketing_jobs.csv", index=False, encoding="utf-8-sig")

# Save as Excel
df.to_excel("naukri_marketing_jobs.xlsx", index=False)

# Save as JSON
df.to_json("naukri_marketing_jobs.json", orient="records", indent=2)

print("✅ Data saved as:")
print("- naukri_marketing_jobs.csv")
print("- naukri_marketing_jobs.xlsx")
print("- naukri_marketing_jobs.json")
