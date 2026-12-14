
from database import CountryDatabaseManager

db = CountryDatabaseManager()

# CREATE
test_country = {
    "country_name": "Testland",
    "capital": "Test City",
    "population": 100000,
    "area": 500.0
}

db.insert_country(test_country)

# READ
print("\nReading Testland:")
print(db.get_country_by_name("Testland"))

# UPDATE
print("\nUpdating Testland:")

updated = db.update_country(
    "Testland",
    "New Test City",
    200000,
    750.0
)

print("Updated:", updated)

# READ AGAIN
print(db.get_country_by_name("Testland"))

# DELETE
print("\nDeleting Testland:")

deleted = db.delete_country("Testland")

print("Deleted:", deleted)

# VERIFY DELETE
print("After deletion:")
print(db.get_country_by_name("Testland"))

db.close()
