"""
Fetch every page of a search result.

The API returns one page at a time. iter_all_properties walks the pages for you
and sleeps between requests so you stay inside the rate limit.

    python examples/08_pagination.py
"""

from dotenv import load_dotenv

from bayut import BayutClient

load_dotenv()


def main():
    client = BayutClient()

    # max_pages keeps this example cheap. Drop it to fetch everything.
    properties = list(
        client.iter_all_properties(
            purpose="for-sale",
            location_id="5416",  # JVC, verified via /autocomplete
            property_type="apartments",
            max_pages=3,
            delay=0.5,
        )
    )

    print(f"Fetched {len(properties)} properties\n")

    prices = [p["price"] for p in properties if p.get("price")]
    if prices:
        print(f"  Cheapest: AED {min(prices):,}")
        print(f"  Dearest:  AED {max(prices):,}")
        print(f"  Average:  AED {round(sum(prices) / len(prices)):,}")


if __name__ == "__main__":
    main()
