"""
Fetch full details for a single property.

Pass an externalID from a search result:

    python examples/03_property_details.py 13495633
"""

import sys

from dotenv import load_dotenv

from bayut import BayutClient

load_dotenv()


def main():
    external_id = sys.argv[1] if len(sys.argv) > 1 else "13495633"

    client = BayutClient()
    details = client.property_details(external_id)

    if not details:
        print(f"No property found for ID {external_id}")
        return

    print(f"Title:     {details.get('title', {}).get('en')}")
    print(f"Price:     AED {details.get('price', 0):,}")
    print(f"Bedrooms:  {details.get('rooms')}")
    print(f"Bathrooms: {details.get('baths')}")
    print(f"Area:      {details.get('area')} sqm")
    print(f"Furnished: {details.get('furnishingStatus')}")
    print(f"Status:    {details.get('completionStatus')}")
    print(f"Verified:  {details.get('isVerified')}")

    amenities = details.get("amenities") or []
    if amenities:
        names = [a.get("text", "") for a in amenities]
        print(f"Amenities: {', '.join(n for n in names if n)}")


if __name__ == "__main__":
    main()
