"""
Find location IDs by name.

Every search endpoint takes a location ID rather than a place name, so this is
usually the first call you make.

    python examples/02_location_autocomplete.py "dubai marina"
"""

import sys

from dotenv import load_dotenv

from bayut import BayutClient

load_dotenv()


def main():
    query = sys.argv[1] if len(sys.argv) > 1 else "dubai marina"

    client = BayutClient()
    data = client.autocomplete(query)
    locations = data.get("locations", [])

    if not locations:
        print(f"No locations matched '{query}'")
        return

    print(f"Locations matching '{query}':\n")
    for loc in locations:
        name = loc.get("name", {}).get("en", "")
        external_id = loc.get("externalID", "")
        ad_count = loc.get("adCount", 0) or 0
        print(f"  {name:<40} ID: {external_id:<8} {ad_count:,} listings")


if __name__ == "__main__":
    main()
