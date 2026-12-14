
import requests
import pandas as pd


# FastAPI endpoint
API_URL = "http://127.0.0.1:8000/countries"


def fetch_countries():

    # Step 1: Send GET request
    response = requests.get(API_URL, timeout=15)

    # Step 2: Check response status
    response.raise_for_status()

    # Step 3: Convert JSON response
    data = response.json()

    # Extract country records
    countries = data["data"]

    return countries


def export_countries():

    # Fetch countries from API
    countries = fetch_countries()

    # Step 4: Convert into Pandas DataFrame
    df = pd.DataFrame(countries)

    # Step 5: Print DataFrame
    print("\n========== COUNTRY DATA ==========\n")
    print(df)

    # Step 6: Export to CSV
    df.to_csv(
        "exported_countries.csv",
        index=False
    )

    print("\nCSV file exported successfully!")

    print("Total Countries:", len(df))


if __name__ == "__main__":

    export_countries()
