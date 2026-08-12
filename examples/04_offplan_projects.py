"""
Search off-plan and new development projects in Dubai.

Off-plan means under construction or recently launched. Useful for investment
research, since payment plans and handover dates differ from ready property.

    python examples/04_offplan_projects.py
"""

from dotenv import load_dotenv

from bayut import BayutClient

load_dotenv()


def main():
    client = BayutClient()

    # Off-plan in Dubai Marina under AED 2M, max 50 percent paid before handover.
    projects = client.search_new_projects(
        location_id="5003",
        pre_handover_payment=50,
        price_max=2_000_000,
    )

    print(f"Found {projects.get('total', 0):,} off-plan projects\n")

    for project in projects.get("properties", [])[:5]:
        title = project.get("title", {}).get("en", "N/A")
        price = project.get("price", 0)
        status = project.get("completionStatus", "unknown")
        print(f"{title}")
        print(f"  From AED {price:,} | {status}\n")


if __name__ == "__main__":
    main()
