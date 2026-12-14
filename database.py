
import sqlite3


class CountryDatabaseManager:

    def __init__(self, db_name="countries.db"):

        # Connect to SQLite database
        self.connection = sqlite3.connect(db_name)

        # Return rows in dictionary-like format
        self.connection.row_factory = sqlite3.Row

        # Create table
        self.create_table()

    # CREATE TABLE
    def create_table(self):

        query = """
        CREATE TABLE IF NOT EXISTS countries (

            country_name TEXT PRIMARY KEY,
            capital TEXT NOT NULL,
            population INTEGER NOT NULL,
            area REAL NOT NULL

        )
        """

        self.connection.execute(query)
        self.connection.commit()

        print("Countries table created successfully!")

    # CREATE - Insert one country
    def insert_country(self, country):

        query = """
        INSERT INTO countries
        (country_name, capital, population, area)
        VALUES (?, ?, ?, ?)
        """

        try:
            self.connection.execute(
                query,
                (
                    country["country_name"],
                    country["capital"],
                    country["population"],
                    country["area"]
                )
            )

            self.connection.commit()
            print("Country inserted:", country["country_name"])

        except sqlite3.IntegrityError:
            print("Country already exists:", country["country_name"])

    # READ - Retrieve all countries
    def get_all_countries(self):

        query = "SELECT * FROM countries"

        cursor = self.connection.execute(query)

        return [dict(row) for row in cursor.fetchall()]

    # READ - Retrieve one country
    def get_country_by_name(self, country_name):

        query = """
        SELECT * FROM countries
        WHERE country_name = ?
        """

        cursor = self.connection.execute(
            query, (country_name,)
        )

        result = cursor.fetchone()

        return dict(result) if result else None

    # UPDATE - Update country details
    def update_country(self, country_name, capital, population, area):

        query = """
        UPDATE countries
        SET capital = ?, population = ?, area = ?
        WHERE country_name = ?
        """

        cursor = self.connection.execute(
            query,
            (capital, population, area, country_name)
        )

        self.connection.commit()

        return cursor.rowcount > 0

    # DELETE - Delete country
    def delete_country(self, country_name):

        query = """
        DELETE FROM countries
        WHERE country_name = ?
        """

        cursor = self.connection.execute(
            query, (country_name,)
        )

        self.connection.commit()

        return cursor.rowcount > 0

    # CLOSE DATABASE CONNECTION
    def close(self):

        self.connection.close()



if __name__ == "__main__":

    from scraper import scrape_countries

    # Create database manager object
    db = CountryDatabaseManager()

    # Fetch data from website
    countries = scrape_countries()

    # Insert scraped countries into database
    for country in countries:
        db.insert_country(country)

    # Retrieve all countries
    print("\n========== DATABASE RECORDS ==========\n")

    all_countries = db.get_all_countries()

    for country in all_countries:
        print(country)

    print("\nTotal Records:", len(all_countries))

    # Close database connection
    db.close()
