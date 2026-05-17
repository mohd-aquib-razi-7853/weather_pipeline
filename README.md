# 🌦️ Weather ETL Pipeline

A lightweight **Extract → Transform → Load** pipeline built in Python that fetches real-time weather data from the [OpenWeatherMap API](https://openweathermap.org/api), transforms it into a clean schema, and loads it into a **PostgreSQL** database — all on an automated hourly schedule.

---

## 📌 Overview

| Stage | What happens |
|-------|-------------|
| **Extract** | Hits the OpenWeatherMap REST API for each configured city and pulls the raw JSON response. |
| **Transform** | Flattens nested JSON, cherry-picks useful fields (temperature, humidity, pressure, wind, etc.), and adds a UTC timestamp. |
| **Load** | Creates the `weather_data` table (if it doesn't exist) and inserts each cleaned record into PostgreSQL. |
| **Schedule** | Uses the `schedule` library to re-run the full pipeline every **1 hour** automatically. |

---

## 🏗️ Architecture

```
┌──────────────────────┐
│   OpenWeatherMap API  │
└──────────┬───────────┘
           │  HTTP GET (per city)
           ▼
┌──────────────────────┐
│      extract.py       │   ← fetches raw JSON for each city
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│     transfrom.py      │   ← cleans & flattens data
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│       load.py         │   ← inserts into PostgreSQL
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│     PostgreSQL DB     │
│   (weather_data tbl)  │
└───────────────────────┘
```

---

## 📁 Project Structure

```
weather_pipeline/
├── main.py            # Entry point — runs pipeline + scheduler
├── config.py          # Loads env vars (API key, DB creds, city list)
├── extract.py         # Extract stage — API calls
├── transfrom.py       # Transform stage — data cleaning
├── load.py            # Load stage — PostgreSQL inserts
├── .env               # Environment variables (git-ignored)
├── .gitignore         # Ignores .env, __pycache__, *.pyc
└── requirements.txt   # Python dependencies
```

---

## 🗄️ Database Schema

The pipeline creates and populates a `weather_data` table with the following columns:

| Column | Type | Description |
|--------|------|-------------|
| `id` | `SERIAL` | Auto-increment primary key |
| `city` | `VARCHAR(100)` | City name |
| `country` | `VARCHAR(10)` | Country code (e.g. `IN`) |
| `temperature` | `DECIMAL(5,2)` | Temperature in °C |
| `feels_like` | `DECIMAL(5,2)` | "Feels like" temperature in °C |
| `humidity` | `INT` | Humidity percentage |
| `pressure` | `INT` | Atmospheric pressure (hPa) |
| `weather_main` | `VARCHAR(50)` | Weather group (e.g. `Clouds`) |
| `weather_description` | `VARCHAR(100)` | Detailed description (e.g. `overcast clouds`) |
| `wind_speed` | `DECIMAL(5,2)` | Wind speed (m/s) |
| `fetched_at` | `TIMESTAMP WITH TIME ZONE` | UTC timestamp of the fetch |

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.8+**
- **PostgreSQL** running locally (or a remote instance)
- An **OpenWeatherMap API key** — [get one free here](https://openweathermap.org/appid)

### 1. Clone the repo

```bash
git clone https://github.com/<your-username>/weather_pipeline.git
cd weather_pipeline
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate   # Linux / macOS
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up the `.env` file

Create a `.env` file in the project root:

```env
API_KEY=your_openweathermap_api_key
DB_HOST=localhost
DB_NAME=weather_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_PORT=5432
```

### 5. Create the PostgreSQL database

```bash
createdb weather_db
# or via psql:
# psql -U postgres -c "CREATE DATABASE weather_db;"
```

### 6. Run the pipeline

```bash
python main.py
```

You should see:

```
=== Weather Pipeline Starting ===

[1/3] Extracting data...
fetched weather for Delhi done
fetched weather for Kolkata done
fetched weather for Patna done

[2/3] Transforming data...

[3/3] Loading into PostgreSQL...
table ready
Loaded 3 records

=== Pipeline Complete  ===

Scheduler running... Pipeline will run every hour.
Press Ctrl+C to stop.
```

---

## ⚙️ Configuration

All configuration lives in `config.py` and is driven by environment variables:

| Variable | Purpose |
|----------|---------|
| `API_KEY` | OpenWeatherMap API key |
| `DB_HOST` | PostgreSQL host |
| `DB_NAME` | Database name |
| `DB_USER` | Database user |
| `DB_PASSWORD` | Database password |
| `DB_PORT` | Database port |

**Cities** are configured directly in `config.py`:

```python
CITIES = ["Delhi", "Kolkata", "Patna"]
```

Edit this list to track weather for different cities.

---

## 🛠️ Tech Stack

- **Python 3** — core language
- **Requests** — HTTP client for API calls
- **psycopg2** — PostgreSQL adapter for Python
- **python-dotenv** — `.env` file loader
- **schedule** — lightweight job scheduler

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
