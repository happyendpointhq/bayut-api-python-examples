"""
Fetch full details for a single property.

Pass an externalID from a search result:

    python examples/03_property_details.py 16128896

Note this endpoint is slower than the search endpoints, often over 30 seconds.
The client raises its timeout automatically for this call.
"""

import sys

from dotenv import load_dotenv

from bayut import BayutClient, amenity_names, location_path, title_of

load_dotenv()


def main():
    external_id = sys.argv[1] if len(sys.argv) > 1 else "16128896"

    client = BayutClient()
    print(f"Fetching {external_id}, this endpoint is slow ...\n")
    details = client.property_details(external_id)

    if not details:
        print(f"No property found for ID {external_id}")
        return

    print(title_of(details))
    print("-" * len(title_of(details)))
    print(f"Price:     AED {details.get('price', 0):,}")
    print(f"Purpose:   {details.get('purpose')}")
    print(f"Bedrooms:  {details.get('rooms')}")
    print(f"Bathrooms: {details.get('baths')}")
    print(f"Area:      {details.get('area', 0):.1f} sqm")
    print(f"Furnished: {details.get('furnishingStatus')}")
    print(f"Status:    {details.get('completionStatus')}")
    print(f"Verified:  {details.get('isVerified')}")
    print(f"Reference: {details.get('referenceNumber')}")
    print(f"Location:  {location_path(details)}")

    agency = details.get("agency") or {}
    if agency:
        print(f"Agency:    {agency.get('name')}")
    if details.get("contactName"):
        print(f"Agent:     {details.get('contactName')}")

    amenities = amenity_names(details)
    if amenities:
        print(f"\nAmenities ({len(amenities)}):")
        for name in amenities[:15]:
            print(f"  - {name}")
        if len(amenities) > 15:
            print(f"  ... and {len(amenities) - 15} more")


if __name__ == "__main__":
    main()
