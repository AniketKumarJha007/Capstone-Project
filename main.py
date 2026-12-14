
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

from database import CountryDatabaseManager


# Create FastAPI application
app = FastAPI(
    title="Country Data API",
    description="REST API to manage country information",
    version="1.0.0"
)


# Pydantic model for request validation
class CountryCreate(BaseModel):

    country_name: str = Field(min_length=1)
    capital: str = Field(min_length=1)
    population: int = Field(ge=0)
    area: float = Field(ge=0)


# Helper function to get database connection
def get_database():

    return CountryDatabaseManager()


# 1. GET - Retrieve all countries
@app.get("/countries")
def get_all_countries():

    db = get_database()

    try:
        countries = db.get_all_countries()

        return {
            "message": "Countries retrieved successfully",
            "total": len(countries),
            "data": countries
        }

    finally:
        db.close()


# 2. GET - Retrieve country by name
@app.get("/countries/{country_name}")
def get_country(country_name: str):

    db = get_database()

    try:
        country = db.get_country_by_name(country_name)

        if country is None:
            raise HTTPException(
                status_code=404,
                detail="Country not found"
            )

        return country

    finally:
        db.close()


# 3. POST - Create a new country
@app.post("/countries", status_code=status.HTTP_201_CREATED)
def create_country(country: CountryCreate):

    db = get_database()

    try:
        existing_country = db.get_country_by_name(
            country.country_name
        )

        if existing_country:
            raise HTTPException(
                status_code=409,
                detail="Country already exists"
            )

        db.insert_country(country.model_dump())

        return {
            "message": "Country created successfully",
            "data": country.model_dump()
        }

    finally:
        db.close()


# 4. PUT - Update existing country
@app.put("/countries/{country_name}")
def update_country(country_name: str, country: CountryCreate):

    db = get_database()

    try:
        existing_country = db.get_country_by_name(
            country_name
        )

        if existing_country is None:
            raise HTTPException(
                status_code=404,
                detail="Country not found"
            )

        updated = db.update_country(
            country_name,
            country.capital,
            country.population,
            country.area
        )

        return {
            "message": "Country updated successfully",
            "data": db.get_country_by_name(country_name)
        }

    finally:
        db.close()


# 5. DELETE - Delete country by name
@app.delete("/countries/{country_name}")
def delete_country(country_name: str):

    db = get_database()

    try:
        deleted = db.delete_country(country_name)

        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="Country not found"
            )

        return {
            "message": "Country deleted successfully",
            "country_name": country_name
        }

    finally:
        db.close()


