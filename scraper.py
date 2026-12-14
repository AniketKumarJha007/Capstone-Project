
import requests
from bs4 import BeautifulSoup


# Website URL
URL = "https://www.scrapethissite.com/pages/simple/"


def scrape_countries():

    # Step 1: Send HTTP request to website
    response = requests.get(URL, timeout=15)

    # Check whether request was successful
    response.raise_for_status()

    # Step 2: Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 3: Find all country containers
    country_elements = soup.find_all("div", class_="country")

    # Step 4: Extract first 20 countries
    countries = []

    for country in country_elements[:20]:

        # Extract country name
        name = country.find(
            "h3", class_="country-name"
        ).get_text(strip=True)

        # Extract capital
        capital = country.find(
            "span", class_="country-capital"
        ).get_text(strip=True)

        # Extract population
        population = int(
            country.find(
                "span", class_="country-population"
            ).get_text(strip=True)
        )

        # Extract area
        area = float(
            country.find(
                "span", class_="country-area"
            ).get_text(strip=True)
        )

        # Create country dictionary
        country_data = {
            "country_name": name,
            "capital": capital,
            "population": population,
            "area": area
        }

        countries.append(country_data)

    return countries


# Main execution
if __name__ == "__main__":

    countries = scrape_countries()

    print("\n========== COUNTRY DATA ==========\n")

    for country in countries:
        print(country)

    print("\nTotal Countries Scraped:", len(countries))
