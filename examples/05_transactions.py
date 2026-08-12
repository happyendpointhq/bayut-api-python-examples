"""
Pull historical sale transactions for an area.

Transaction data is what listings cannot tell you: what property actually sold
for, rather than what sellers asked.

    python examples/05_transactions.py
"""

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

    print(f"Total transactions in the last 12 months: {data.get('total', 0):,}\n")

    for txn in data.get("transactions", [])[:10]:
        date = txn.get("date", "")
        price = txn.get("price", 0) or 0
        area = txn.get("area", 0) or 0
        rooms = txn.get("rooms", "")
        price_per_sqm = round(price / area) if area else 0
        print(f"  {date}  AED {price:>12,}  {area:>7.0f} sqm  {rooms} bed  AED {price_per_sqm:,}/sqm")


if __name__ == "__main__":
    main()
