
# 🌍 Country Data Pipeline & Analytics System

A Python-based data pipeline that scrapes country information from the web, stores it in an SQLite database, exposes REST APIs using FastAPI, and performs data analysis and visualization.

This project demonstrates practical implementation of **Web Scraping, Database Management, REST API Development, CRUD Operations, Data Processing, and Data Visualization**.

## 🚀 Project Overview

The Country Data Pipeline & Analytics System automates the process of collecting, storing, managing, and analyzing country-related information.

It extracts data for the first 20 countries, stores the information in an SQLite database, provides RESTful APIs for managing records, and generates CSV reports and visual analytics.

## ✨ Key Features

- **Web Scraping:** Extracts country information using Requests and BeautifulSoup.
- **Database Management:** Stores country records in an SQLite database.
- **CRUD Operations:** Supports Create, Read, Update, and Delete operations.
- **REST API:** Provides APIs using FastAPI.
- **Python Client:** Communicates with the REST API to perform database operations.
- **CSV Export:** Exports country data into CSV format using Pandas.
- **Data Visualization:** Generates a chart comparing country population and area.
- **Object-Oriented Design:** Uses a `CountryDatabaseManager` class for database operations.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core Programming Language |
| Requests | Sending HTTP Requests |
| BeautifulSoup | Web Scraping |
| SQLite | Database Management |
| FastAPI | REST API Development |
| Uvicorn | Running the FastAPI Server |
| Pydantic | Data Validation |
| Pandas | Data Processing & CSV Export |
| Matplotlib | Data Visualization |

## 🏗️ Project Architecture

```text
        Web Source
            |
            v
      Web Scraper
   (Requests + BS4)
            |
            v
      SQLite Database
       (countries.db)
            |
       +----+----+
       |         |
       v         v
   FastAPI    CSV Export
   REST API    (Pandas)
       |
       v
   Python Client

            |
            v
    Data Visualization
      (Matplotlib)
            |
            v
  Population vs Area Chart
```

## 📂 Project Structure

```text
CountryDataPipeline/
│
├── scraper.py
├── database.py
├── main.py
├── client.py
├── visualize.py
│
├── requirements.txt
│
├── countries.db
├── exported_countries.csv
├── population_vs_area.png
│
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/CountryDataPipeline.git
```

### 2. Navigate to the Project Directory

```bash
cd CountryDataPipeline
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## ▶️ How to Run the Project

Follow these steps to execute the complete pipeline.

### Step 1: Scrape Country Data

```bash
python scraper.py
```

Extracts country information from the web.

### Step 2: Initialize and Store Data

```bash
python database.py
```

Creates the SQLite database and stores the scraped country records.

### Step 3: Start the FastAPI Server

```bash
uvicorn main:app --reload
```

The API server will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### Step 4: Run the Python Client

Open another terminal and execute:

```bash
python client.py
```

The client interacts with the FastAPI endpoints to perform database operations.

### Step 5: Export Data to CSV

The project supports exporting country records into CSV format using Pandas.

Output file:

```text
exported_countries.csv
```

### Step 6: Generate Data Visualization

```bash
python visualize.py
```

Generates a visualization comparing population and area across countries.

Output file:

```text
population_vs_area.png
```

## 🔗 API Endpoints

The project provides the following REST API endpoints:

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/countries` | Retrieve all countries |
| GET | `/countries/{country_name}` | Retrieve a specific country |
| POST | `/countries` | Add a new country |
| PUT | `/countries/{country_name}` | Update country details |
| DELETE | `/countries/{country_name}` | Delete a country |

### Example API Request

**GET All Countries**

```http
GET /countries
```

**POST New Country**

```json
{
    "country_name": "India",
    "capital": "New Delhi",
    "population": 1400000000,
    "area": 3287263
}
```

## 📊 Project Visualization

The following visualization represents the comparison of country populations and geographical areas generated using Matplotlib.

![Population vs Area Chart](population_vs_area.png)

## 📊 Project Outputs

The project generates the following outputs:

| Output | Description |
|---|---|
| `countries.db` | SQLite database containing country records |
| `exported_countries.csv` | Exported country dataset |
| `population_vs_area.png` | Population vs Area visualization |

## 🎯 Concepts Demonstrated

Through this project, the following concepts are implemented:

- Web Scraping and HTTP Requests
- Python Object-Oriented Programming
- SQLite Database Connectivity
- SQL CRUD Operations
- RESTful API Development
- API Integration using Python Requests
- Data Processing using Pandas
- Data Visualization using Matplotlib
- Virtual Environment and Dependency Management

## 👨‍💻 Author

**Aniket Kumar Jha**

- GitHub: [AniketKumarJha007](https://github.com/AniketKumarJha007)
- LinkedIn: [Add Your LinkedIn Profile](https://www.linkedin.com/)

---

⭐ If you find this project useful, consider giving it a star!
