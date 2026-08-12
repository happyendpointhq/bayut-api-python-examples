"""
Pull historical sale transactions for an area.

Transactions are what property actually sold for, as opposed to listings, which
are what sellers are asking. For valuation and investment work, transactions are
the more honest number.

    python examples/05_transactions.py

Note this endpoint returns Algolia-style results: `hits` rather than a named
collection, with `nbHits` and `nbPages` for paging.
"""

import statistics

from dotenv import load_dotenv

from bayut import BayutClient

load_dotenv()


def main():
    client = BayutClient()

    data = client.transactions(
        purpose="for-sale",
        location_id="5003",  # Dubai Marina
        time_period="12m",
    )

    hits = data.get("hits", [])
    print(f"Transactions found: {data.get('nbHits', 0):,} across {data.get('nbPages', 0)} pages")
    print(f"Showing the {min(10, len(hits))} most recent\n")

    print(f"{'Date':<12}{'Amount':>16}{'Area':>10}{'Beds':>6}{'AED/sqm':>12}  Location")
    print("-" * 96)

    for hit in hits[:10]:
        date = (hit.get("date_transaction_nk") or "")[:10]
        amount = float(hit.get("transaction_amount") or 0)
        area = float(hit.get("builtup_area_sqm") or 0)
        beds = hit.get("beds") or "-"
        per_sqm = float(hit.get("transaction_per_sqm_amount") or 0)
        where = hit.get("bayut_location_l4_name_en") or hit.get("bayut_leaf_location_name_en") or ""
        print(
            f"{date:<12}{amount:>16,.0f}{area:>9.0f}m{beds:>6}{per_sqm:>12,.0f}  {where[:34]}"
        )

    # Summary statistics across the page.
    per_sqm_values = [
        float(h["transaction_per_sqm_amount"])
        for h in hits
        if h.get("transaction_per_sqm_amount")
    ]
    if per_sqm_values:
        print(f"\nPrice per sqm across {len(per_sqm_values)} transactions:")
        print(f"  Median: AED {statistics.median(per_sqm_values):,.0f}")
        print(f"  Range:  AED {min(per_sqm_values):,.0f} to {max(per_sqm_values):,.0f}")

    # Primary sales are developer-to-buyer. Resales are owner-to-buyer.
    markets = {}
    for hit in hits:
        markets[hit.get("sale_market_name", "Unknown")] = (
            markets.get(hit.get("sale_market_name", "Unknown"), 0) + 1
        )
    if markets:
        print("\nSale type breakdown:")
        for market, count in sorted(markets.items(), key=lambda kv: -kv[1]):
            print(f"  {market}: {count}")


if __name__ == "__main__":
    main()
