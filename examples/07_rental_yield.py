"""
Calculate gross rental yield by area.

Gross yield is annual rent divided by purchase price. It ignores service
charges, maintenance, and vacancy, so treat it as a first-pass screen rather
than a real return figure.

    python examples/07_rental_yield.py
"""

import statistics

from dotenv import load_dotenv

from bayut import BayutClient

load_dotenv()

# Location IDs verified against /autocomplete. Do not guess these; a wrong ID
# silently returns a different area rather than an error.
AREAS = {
    "Dubai Marina": "5003",
    "JVC": "5416",
    "Business Bay": "5093",
    "Downtown Dubai": "6901",
    "JLT": "5152",
}


def gross_yield(client, location_id, property_type="apartments", rooms="1"):
    """Compare median asking sale price against median annual asking rent."""
    sale = client.search_properties(
        purpose="for-sale", location_id=location_id, property_type=property_type, rooms=rooms
    )
    rent = client.search_properties(
        purpose="for-rent", location_id=location_id, property_type=property_type, rooms=rooms
    )

    sale_prices = [p["price"] for p in sale.get("properties", []) if p.get("price")]
    rent_prices = [p["price"] for p in rent.get("properties", []) if p.get("price")]

    if not sale_prices or not rent_prices:
        return None

    # Median, not mean. Property listings have long price tails that drag a mean
    # well away from anything typical.
    med_sale = statistics.median(sale_prices)
    med_rent = statistics.median(rent_prices)

    return {
        "median_sale_aed": round(med_sale),
        "median_annual_rent_aed": round(med_rent),
        "gross_yield_pct": round((med_rent / med_sale) * 100, 2),
        "sample_sale": len(sale_prices),
        "sample_rent": len(rent_prices),
    }


def main():
    client = BayutClient()

    print("Gross rental yield, 1-bed apartments\n")
    print(f"{'Area':<18}{'Yield':>8}{'Median sale':>16}{'Median rent':>16}{'Sample':>10}")
    print("-" * 68)

    for area, location_id in AREAS.items():
        result = gross_yield(client, location_id)
        if not result:
            print(f"{area:<18}{'no data':>8}")
            continue
        print(
            f"{area:<18}"
            f"{result['gross_yield_pct']:>7}%"
            f"{result['median_sale_aed']:>16,}"
            f"{result['median_annual_rent_aed']:>16,}"
            f"{result['sample_sale'] + result['sample_rent']:>10}"
        )

    print("\nAsking prices, not transaction prices. Yields are indicative only.")


if __name__ == "__main__":
    main()
