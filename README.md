# Bayut API Python Examples

Working Python examples for the [Bayut Property Data API](https://rapidapi.com/happyendpoint/api/uae-real-estate3/):
search Dubai and UAE property listings for sale and rent, look up off-plan
projects, pull agent and agency profiles, and read historical sale transactions.
Everything comes back as clean JSON over a normal REST API, so there is no
scraping, no headless browser, and no proxy rotation to maintain.

Built and maintained by [Happy Endpoint](https://happyendpoint.com). Full API
reference at [bayutapi.dev](https://bayutapi.dev).

---

## What is the Bayut API?

Bayut is the largest property portal in the UAE. This API gives you programmatic
access to its data: listings for sale and rent across Dubai, Abu Dhabi, Sharjah
and the rest of the UAE, off-plan development projects, real estate agents and
agencies, and historical transaction records.

- UAE-wide coverage
- Clean JSON responses, no HTML parsing
- Available on RapidAPI with a free tier

---

## Getting started

### 1. Get an API key

Subscribe to the API on RapidAPI. There is a free plan:
https://rapidapi.com/happyendpoint/api/uae-real-estate3/

### 2. Install

```bash
git clone https://github.com/happyendpointhq/bayut-api-python-examples.git
cd bayut-api-python-examples
pip install -r requirements.txt
```

### 3. Add your key

```bash
cp .env.example .env
# then edit .env and paste your key
```

### 4. Run an example

```bash
python examples/02_location_autocomplete.py "dubai marina"
python examples/01_search_properties.py
```

---

## Examples

Each script runs standalone. They share a small client in `bayut/client.py` that
handles auth, retries, rate limiting, and error messages.

| Script | What it does |
|---|---|
| [`01_search_properties.py`](examples/01_search_properties.py) | Search listings by area, price, type, and bedrooms |
| [`02_location_autocomplete.py`](examples/02_location_autocomplete.py) | Turn a place name into the location ID every other endpoint needs |
| [`03_property_details.py`](examples/03_property_details.py) | Full record for a single property, including amenities |
| [`04_offplan_projects.py`](examples/04_offplan_projects.py) | Off-plan and new developments, filtered by payment plan |
| [`05_transactions.py`](examples/05_transactions.py) | Historical sale transactions with price per sqm |
| [`06_agents.py`](examples/06_agents.py) | Search agents by area and pull their profiles |
| [`07_rental_yield.py`](examples/07_rental_yield.py) | Compare gross rental yield across Dubai areas |
| [`08_pagination.py`](examples/08_pagination.py) | Walk every page of a result set safely |
| [`09_export_csv.py`](examples/09_export_csv.py) | Export search results to CSV for analysis |

### The short version

```python
from bayut import BayutClient

client = BayutClient()          # reads RAPIDAPI_KEY from the environment

# Find the location ID for an area
locations = client.autocomplete("dubai marina")["locations"]
location_id = locations[0]["externalID"]

# Search it
result = client.search_properties(
    purpose="for-sale",
    location_id=location_id,
    property_type="apartments",
    rooms="1",
    price_max=1_500_000,
)

print(f"{result['total']:,} properties")
for prop in result["properties"][:5]:
    print(prop["title"]["en"], f"AED {prop['price']:,}")
```

---

## Endpoint reference

| Endpoint | Returns |
|---|---|
| `GET /autocomplete` | Location search. Returns the externalIDs other endpoints need |
| `GET /search-property` | Listings for sale or rent |
| `GET /property-details` | Full record for one property |
| `GET /search-new-projects` | Off-plan and new development projects |
| `GET /agent-search` | Agents by location |
| `GET /agent-search-by-name` | Agents by name |
| `GET /agent-details` | Full agent profile |
| `GET /agent-properties` | All listings from one agent |
| `GET /agency-search` | Agencies by location |
| `GET /agency-search-by-name` | Agencies by name |
| `GET /agency-details` | Full agency profile |
| `GET /agency-agents` | Agents within an agency |
| `GET /agency-properties` | All listings from one agency |
| `GET /developer-search-by-name` | Developers by name |
| `GET /transactions` | Historical transaction data |
| `GET /amenities-search` | Amenity names available as search filters |

---

## Common location IDs

| Area | externalID |
|---|---|
| Dubai (whole emirate) | 1 |
| Abu Dhabi (whole emirate) | 3 |
| Palm Jumeirah | 5002 |
| Dubai Marina | 5003 |
| JLT (Jumeirah Lake Towers) | 5006 |
| Business Bay | 5460 |
| JVC (Jumeirah Village Circle) | 6388 |
| Downtown Dubai | 6901 |
| Dubai Hills Estate | 11621 |

Use `/autocomplete` for anywhere else.

---

## FAQ

### Do I need to scrape Bayut to get this data?

No. That is the point of the API. Scraping property portals means maintaining
selectors that break, rotating proxies, and handling bot detection, and it puts
you on the wrong side of most portals' terms. This is a REST API that returns
JSON.

### Is there a free tier?

Yes. RapidAPI hosts a free plan with a monthly request quota, which is enough to
run every example in this repo and build a prototype.

### How do I find the location ID for an area?

Call `/autocomplete` with the area name. It returns matching locations with their
`externalID`, which is what `/search-property` and the other endpoints expect. See
[`02_location_autocomplete.py`](examples/02_location_autocomplete.py).

### What is the difference between listings and transactions?

Listings are asking prices, what sellers currently want. Transactions are what
property actually sold for. If you are doing valuation or investment analysis,
transactions are the more honest number. See
[`05_transactions.py`](examples/05_transactions.py).

### Can I get bulk historical data instead of calling the API?

Yes. Happy Endpoint sells bulk Bayut datasets of 100K+ records as a one-off file.
Email happyendpointhq@gmail.com, or see
[happyendpoint.com/datasets](https://happyendpoint.com/datasets).

### Why am I getting a 403?

Usually your RapidAPI plan does not cover that endpoint, or the monthly quota is
used up. The client raises a `BayutAPIError` with that explanation rather than a
bare stack trace.

### Does this cover other UAE property portals?

PropertyFinder has its own API. See
[propertyfinder-api](https://github.com/happyendpointhq/propertyfinder-api).

---

## Related repos

- [bayut-api](https://github.com/happyendpointhq/bayut-api) - full endpoint documentation
- [bayut-api-javascript-nextjs](https://github.com/happyendpointhq/bayut-api-javascript-nextjs) - the same examples in JavaScript and Next.js
- [bayut-api-postman-collection](https://github.com/happyendpointhq/bayut-api-postman-collection) - try the endpoints without writing code
- [dubai-rental-yield-calculator](https://github.com/happyendpointhq/dubai-rental-yield-calculator) - a CLI tool built on this API
- [uae-real-estate-data-guide](https://github.com/happyendpointhq/uae-real-estate-data-guide) - every way to get UAE property data, including the alternatives

---

## About Happy Endpoint

[Happy Endpoint](https://happyendpoint.com) builds and maintains real-time data
APIs for property portals, retailers, and marketplaces. All APIs are available on
RapidAPI with a free tier.

- Catalogue: [happyendpoint.com/library](https://happyendpoint.com/library)
- Datasets: [happyendpoint.com/datasets](https://happyendpoint.com/datasets)
- Documentation: [docs.happyendpoint.com](https://docs.happyendpoint.com)
- Contact: happyendpointhq@gmail.com

## Licence

MIT. See [LICENSE](LICENSE).
