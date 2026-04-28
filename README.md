Bayut API Python Examples

Python code examples for the [Bayut Property Data API](https://rapidapi.com/happyendpoint/api/uae-real-estate3/) - search Dubai and UAE real estate listings, agents, agencies, off-plan projects, and transaction history.

Built and maintained by [Happy Endpoint](https://happyendpoint.com) - full API docs at [bayutapi.dev](https://bayutapi.dev).

---

## What is the Bayut API?

Bayut is the largest property portal in the UAE. This API gives you programmatic access to their data - property listings for sale and rent, off-plan development projects, real estate agents, agencies, and historical transaction records.

No scraping. No proxies. Just clean JSON responses.

- UAE-wide coverage (Dubai, Abu Dhabi, Sharjah, and more)
- Sub-400ms response times
- Available on RapidAPI: [rapidapi.com/happyendpoint/api/bayut14](https://rapidapi.com/happyendpoint/api/uae-real-estate3/)

---

## Getting Started

### 1. Get your API key

Sign up on RapidAPI and subscribe to the Bayut API (free plan available):
https://rapidapi.com/happyendpoint/api/uae-real-estate3/

### 2. Install dependencies

```bash
pip install requests python-dotenv
```

### 3. Set up your environment

Create a `.env` file:

```
RAPIDAPI_KEY=your_key_here
```

---

## Examples

### Search for properties

```python
import requests
import os
from dotenv import load_dotenv

load_dotenv()

HEADERS = {
    "x-rapidapi-host": "uae-real-estate3.p.rapidapi.com",
    "x-rapidapi-key": os.getenv("RAPIDAPI_KEY")
}

def search_properties(purpose="for-sale", location_id=None, property_type=None,
                      rooms=None, price_min=None, price_max=None, page=1):
    params = {
        "purpose": purpose,
        "sort_order": "popular",
        "page": page,
        "langs": "en"
    }

    if location_id:
        params["location_ids"] = location_id
    if property_type:
        params["property_type"] = property_type
    if rooms:
        params["rooms"] = rooms
    if price_min:
        params["price_min"] = price_min
    if price_max:
        params["price_max"] = price_max

    response = requests.get(
        "https://uae-real-estate3.p.rapidapi.com/search-property",
        params=params,
        headers=HEADERS
    )
    response.raise_for_status()
    return response.json()["data"]


# Search for 1-bedroom apartments for sale in Dubai Marina
result = search_properties(
    purpose="for-sale",
    location_id="5003",   # Dubai Marina
    property_type="apartments",
    rooms="1",
    price_max=1500000
)

print(f"Found {result['total']} properties")
for prop in result["properties"][:5]:
    title = prop.get("title", {}).get("en", "N/A")
    price = prop.get("price", 0)
    rooms = prop.get("rooms", 0)
    area = prop.get("area", 0)
    print(f"  {title}")
    print(f"  AED {price:,} | {rooms} bed | {area:.0f} sqm")
    print()
```

---

### Location autocomplete

Before searching properties, you need a location ID. Use the autocomplete endpoint to find it.

```python
def get_location(query, langs="en"):
    response = requests.get(
        "https://uae-real-estate3.p.rapidapi.com/autocomplete",
        params={"query": query, "langs": langs},
        headers=HEADERS
    )
    response.raise_for_status()
    locations = response.json()["data"]["locations"]
    return locations


locations = get_location("dubai marina")
for loc in locations:
    name = loc.get("name", {}).get("en", "")
    external_id = loc.get("externalID", "")
    ad_count = loc.get("adCount", 0)
    print(f"{name} - ID: {external_id} - {ad_count:,} listings")
```

Output:
```
Dubai Marina - ID: 5003 - 12450 listings
```

---

### Get property details

```python
def get_property_details(external_id, langs="en"):
    response = requests.get(
        "https://uae-real-estate3.p.rapidapi.com/property-details",
        params={"external_id": external_id, "langs": langs},
        headers=HEADERS
    )
    response.raise_for_status()
    return response.json()["data"]


# Get full details for a specific property
# (use externalID from search results)
details = get_property_details("13495633")

if details:
    print(f"Title: {details.get('title', {}).get('en')}")
    print(f"Price: AED {details.get('price', 0):,}")
    print(f"Bedrooms: {details.get('rooms')}")
    print(f"Bathrooms: {details.get('baths')}")
    print(f"Area: {details.get('area')} sqm")
    print(f"Furnished: {details.get('furnishingStatus')}")
    print(f"Status: {details.get('completionStatus')}")
    print(f"Verified: {details.get('isVerified')}")

    amenities = details.get("amenities") or []
    if amenities:
        amenity_names = [a.get("text", "") for a in amenities]
        print(f"Amenities: {', '.join(amenity_names)}")
```

---

### Search off-plan projects

```python
def search_offplan(location_id=None, completion_percentage=None,
                   max_pre_handover=None, price_max=None, page=1):
    params = {
        "property_type": "residential",
        "sort_order": "latest",
        "page": page
    }

    if location_id:
        params["location_ids"] = location_id
    if completion_percentage:
        params["completion_percentage"] = completion_percentage
    if max_pre_handover:
        params["pre_handover_payment"] = max_pre_handover
    if price_max:
        params["price_max"] = price_max

    response = requests.get(
        "https://uae-real-estate3.p.rapidapi.com/search-new-projects",
        params=params,
        headers=HEADERS
    )
    response.raise_for_status()
    return response.json()["data"]


# Find off-plan projects in Dubai Marina under AED 2M
# with less than 50% pre-handover payment
projects = search_offplan(
    location_id="5003",
    max_pre_handover=50,
    price_max=2000000
)

print(f"Found {projects['total']} off-plan projects")
for project in projects["properties"][:3]:
    title = project.get("title", {}).get("en", "N/A")
    price = project.get("price", 0)
    print(f"  {title} - AED {price:,}")
```

---

### Transaction history

```python
def get_transactions(purpose="for-sale", location_id=None, time_period="12m",
                     category="residential", page=1):
    params = {
        "purpose": purpose,
        "time_period": time_period,
        "sort": "date_desc",
        "page": page
    }

    if location_id:
        params["location_ids"] = location_id
    if category:
        params["category_ids"] = category

    response = requests.get(
        "https://uae-real-estate3.p.rapidapi.com/transactions",
        params=params,
        headers=HEADERS
    )
    response.raise_for_status()
    return response.json()["data"]


# Get last 12 months of sale transactions in Dubai Marina
transactions = get_transactions(
    purpose="for-sale",
    location_id="5003",
    time_period="12m"
)

print(f"Total transactions: {transactions['total']}")
```

---

### Search agents

```python
def search_agents(location_id, purpose="for-sale", category="residential", page=1):
    response = requests.get(
        "https://uae-real-estate3.p.rapidapi.com/agent-search",
        params={
            "location_ids": location_id,
            "purpose": purpose,
            "category": category,
            "page": page,
            "langs": "en"
        },
        headers=HEADERS
    )
    response.raise_for_status()
    return response.json()["data"]


def get_agent_details(agent_id):
    response = requests.get(
        "https://uae-real-estate3.p.rapidapi.com/agent-details",
        params={"agent_id": agent_id, "langs": "en"},
        headers=HEADERS
    )
    response.raise_for_status()
    return response.json()["data"]
```

---

### Calculate rental yield

This example pulls both sale and rental prices for the same area and calculates gross rental yield.

```python
import statistics

def calculate_rental_yield(location_id, property_type="apartments", rooms="1"):
    # Fetch sale prices
    sale_data = search_properties(
        purpose="for-sale",
        location_id=location_id,
        property_type=property_type,
        rooms=rooms
    )

    # Fetch annual rental prices
    rent_data = search_properties(
        purpose="for-rent",
        location_id=location_id,
        property_type=property_type,
        rooms=rooms
    )

    sale_prices = [p["price"] for p in sale_data["properties"] if p.get("price")]
    rent_prices = [p["price"] for p in rent_data["properties"] if p.get("price")]

    if not sale_prices or not rent_prices:
        return None

    avg_sale = statistics.mean(sale_prices)
    avg_rent = statistics.mean(rent_prices)
    gross_yield = (avg_rent / avg_sale) * 100

    return {
        "location_id": location_id,
        "property_type": property_type,
        "bedrooms": rooms,
        "avg_sale_price_aed": round(avg_sale),
        "avg_annual_rent_aed": round(avg_rent),
        "gross_yield_pct": round(gross_yield, 2),
        "sample_sale": len(sale_prices),
        "sample_rent": len(rent_prices)
    }


# Compare yields across areas
areas = {
    "Dubai Marina": "5003",
    "JVC": "6388",
    "Business Bay": "5460"
}

for area_name, location_id in areas.items():
    result = calculate_rental_yield(location_id)
    if result:
        print(f"{area_name}: {result['gross_yield_pct']}% gross yield")
        print(f"  Avg sale: AED {result['avg_sale_price_aed']:,}")
        print(f"  Avg rent: AED {result['avg_annual_rent_aed']:,}/year")
```

---

### Fetch all pages (pagination helper)

```python
import time

def fetch_all_properties(purpose, location_id, property_type=None, delay=0.5):
    """
    Fetch all pages of results for a given search.
    Use delay to avoid hitting rate limits.
    """
    all_properties = []
    page = 1

    while True:
        data = search_properties(
            purpose=purpose,
            location_id=location_id,
            property_type=property_type,
            page=page
        )

        properties = data.get("properties", [])
        all_properties.extend(properties)

        total_pages = data.get("totalPages", 1)
        print(f"Fetched page {page}/{total_pages} ({len(all_properties)} total)")

        if page >= total_pages:
            break

        page += 1
        time.sleep(delay)  # be polite to the API

    return all_properties


# Fetch all apartments for sale in JVC
all_jvc = fetch_all_properties(
    purpose="for-sale",
    location_id="6388",
    property_type="apartments"
)

print(f"Total properties fetched: {len(all_jvc)}")
```

---

### Export to CSV

```python
import csv

def export_to_csv(properties, filename="properties.csv"):
    if not properties:
        print("No properties to export")
        return

    fields = [
        "externalID", "title_en", "price", "rooms", "baths",
        "area_sqm", "area_sqft", "purpose", "completionStatus",
        "furnishingStatus", "isVerified", "referenceNumber"
    ]

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()

        for p in properties:
            area_sqm = p.get("area") or 0
            writer.writerow({
                "externalID": p.get("externalID", ""),
                "title_en": p.get("title", {}).get("en", ""),
                "price": p.get("price", ""),
                "rooms": p.get("rooms", ""),
                "baths": p.get("baths", ""),
                "area_sqm": round(area_sqm, 2),
                "area_sqft": round(area_sqm * 10.764, 2),
                "purpose": p.get("purpose", ""),
                "completionStatus": p.get("completionStatus", ""),
                "furnishingStatus": p.get("furnishingStatus", ""),
                "isVerified": p.get("isVerified", ""),
                "referenceNumber": p.get("referenceNumber", "")
            })

    print(f"Exported {len(properties)} properties to {filename}")


export_to_csv(result["properties"], "dubai_marina_apartments.csv")
```

---

## Available Endpoints

| Endpoint | Description |
|---|---|
| `GET /autocomplete` | Location search - returns externalIDs for use in other endpoints |
| `GET /search-property` | Search listings for sale or rent |
| `GET /property-details` | Full details for a single property |
| `GET /search-new-projects` | Off-plan and new development projects |
| `GET /agent-search` | Search agents by location |
| `GET /agent-search-by-name` | Search agents by name |
| `GET /agent-details` | Full agent profile |
| `GET /agent-properties` | All listings by a specific agent |
| `GET /agency-search` | Search agencies by location |
| `GET /agency-search-by-name` | Search agencies by name |
| `GET /agency-details` | Full agency profile |
| `GET /agency-agents` | All agents in an agency |
| `GET /agency-properties` | All listings by an agency |
| `GET /developer-search-by-name` | Search developers by name |
| `GET /transactions` | Historical transaction data |
| `GET /amenities-search` | Available amenity names for filtering |

---

## Common Location IDs

| Area | externalID |
|---|---|
| Dubai Marina | 5003 |
| Downtown Dubai | 6901 |
| Palm Jumeirah | 5002 |
| Business Bay | 5460 |
| JVC (Jumeirah Village Circle) | 6388 |
| Dubai Hills Estate | 11621 |
| JLT (Jumeirah Lake Towers) | 5006 |
| Dubai (whole emirate) | 1 |
| Abu Dhabi (whole emirate) | 3 |

Use `/autocomplete` to find IDs for any other area.

---

## Error Handling

```python
import requests

def safe_api_call(url, params, headers, max_retries=3):
    for attempt in range(max_retries):
        try:
            response = requests.get(url, params=params, headers=headers, timeout=10)

            if response.status_code == 429:
                # Rate limited - wait and retry
                wait = 2 ** attempt
                print(f"Rate limited. Waiting {wait}s...")
                time.sleep(wait)
                continue

            if response.status_code == 400:
                error = response.json()
                print(f"Bad request: {error.get('message')}")
                return None

            response.raise_for_status()
            return response.json()

        except requests.exceptions.Timeout:
            print(f"Timeout on attempt {attempt + 1}")
        except requests.exceptions.RequestException as e:
            print(f"Request error: {e}")
            return None

    return None
```

---

## Links

- API on RapidAPI: https://rapidapi.com/happyendpoint/api/uae-real-estate3/
- Full documentation: https://bayutapi.dev
- Happy Endpoint website: https://happyendpoint.com
- Twitter: https://x.com/happyendpointhq
- Email: happyendpointhq@gmail.com

Need bulk Bayut data (100K+ records)? Contact happyendpointhq@gmail.com

---

## License

MIT - use these examples however you like.
