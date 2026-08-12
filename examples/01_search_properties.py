"""
Search Dubai property listings for sale or rent.

    python examples/01_search_properties.py
"""

from dotenv import load_dotenv

from bayut import BayutClient

load_dotenv()


def main():
    client = BayutClient()

    # 1-bedroom apartments for sale in Dubai Marina, under AED 1.5M.
    result = client.search_properties(
        purpose="for-sale",
        location_id="5003",  # Dubai Marina, from /autocomplete
        property_type="apartments",
        rooms="1",
        price_max=1_500_000,
    )

    print(f"Found {result.get('total', 0):,} properties\n")

    for prop in result.get("properties", [])[:5]:
        title = prop.get("title", {}).get("en", "N/A")
        price = prop.get("price", 0)
        rooms = prop.get("rooms", 0)
        area = prop.get("area", 0) or 0
        print(title)
        print(f"  AED {price:,} | {rooms} bed | {area:.0f} sqm")
        print(f"  ID: {prop.get('externalID')}\n")


if __name__ == "__main__":
    main()
