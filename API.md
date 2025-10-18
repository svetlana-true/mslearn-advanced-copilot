# Travel Weather API Documentation

## Overview

The Travel Weather API provides historical weather data for cities around the world, helping users access temperature ranges for different months to assist with travel planning.

## API Endpoints

### 1. Root (`GET /`)
Redirects to the API documentation interface.
```bash
curl http://localhost:8000/
# Redirects to /docs
```

### 2. List Countries (`GET /countries`)
Returns all available countries in the dataset.

**Response:**
```json
[
  "England",
  "France",
  "Germany",
  "Italy",
  "Peru",
  "Portugal",
  "Spain"
]
```

### 3. List Cities (`GET /countries/{country}`)
Returns all available cities for a specific country.

**Parameters:**
- `country` (string): Name of the country

**Example:**
```bash
curl http://localhost:8000/countries/Spain
```

**Success Response:**
```json
["Seville"]
```

**Error Response (404):**
```json
{
  "detail": "Country not found"
}
```

### 4. Monthly Weather Data (`GET /countries/{country}/{city}/{month}`)
Returns weather data for a specific city and month.

**Parameters:**
- `country` (string): Name of the country
- `city` (string): Name of the city
- `month` (string): Month name (e.g., "January")

**Example:**
```bash
curl http://localhost:8000/countries/Spain/Seville/January
```

**Success Response:**
```json
{
  "high": 45,
  "low": 36
}
```

**Error Responses:**
- Country not found (404):
  ```json
  {
    "detail": "Country not found"
  }
  ```
- City not found (404):
  ```json
  {
    "detail": "City not found"
  }
  ```
- Month not found (404):
  ```json
  {
    "detail": "Month not found"
  }
  ```

## Running the API

1. Install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Start the server:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

3. Access the API:
   - API Root: http://localhost:8000
   - Interactive Documentation: http://localhost:8000/docs

## Testing

Run the test suite using pytest:
```bash
pytest test_main.py -v
```

The tests cover:
- API endpoint accessibility
- Country listing
- City retrieval for Spain
- Weather data access
- Error handling for invalid requests

## Data Format

Weather data is stored in `weather.json` with the following structure:
```json
{
  "Country": {
    "City": {
      "Month": {
        "high": number,  // High temperature in Fahrenheit
        "low": number    // Low temperature in Fahrenheit
      }
    }
  }
}
```