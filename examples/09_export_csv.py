"""
Export search results to CSV.

    python examples/09_export_csv.py

Writes dubai_marina_apartments.csv in the working directory.
"""

import csv

from dotenv import load_dotenv

from bayut import BayutClient

load_dotenv()

FIELDS = [
    "externalID",
    "title_en",
    "price",
    "rooms",
    "baths",
    "area_sqm",
    "area_sqft",
    "purpose",
    "completionStatus",
    "furnishingStatus",
    "isVerified",
    "referenceNumber",
]

SQM_TO_SQFT = 10.7639


def to_row(prop):
    area_sqm = prop.get("area") or 0
    return {
        "externalID": prop.get("externalID", ""),
        "title_en": prop.get("title", {}).get("en", ""),
        "price": prop.get("price", ""),
        "rooms": prop.get("rooms", ""),
        "baths": prop.get("baths", ""),
        "area_sqm": round(area_sqm, 2),
        "area_sqft": round(area_sqm * SQM_TO_SQFT, 2),
        "purpose": prop.get("purpose", ""),
        "completionStatus": prop.get("completionStatus", ""),
        "furnishingStatus": prop.get("furnishingStatus", ""),
        "isVerified": prop.get("isVerified", ""),
        "referenceNumber": prop.get("referenceNumber", ""),
    }


def export(properties, filename):
    if not properties:
        print("Nothing to export")
        return

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(to_row(p) for p in properties)

    print(f"Exported {len(properties)} properties to {filename}")


def main():
    client = BayutClient()

    properties = list(
        client.iter_all_properties(
            purpose="for-sale",
            location_id="5003",
            property_type="apartments",
            max_pages=2,
        )
    )

    export(properties, "dubai_marina_apartments.csv")


if __name__ == "__main__":
    main()
