"""
Search real estate agents and pull their listings.

    python examples/06_agents.py
"""

from dotenv import load_dotenv

from bayut import BayutClient

load_dotenv()


def main():
    client = BayutClient()

    agents_data = client.search_agents(location_id="5003", purpose="for-sale")
    agents = agents_data.get("agents", [])

    print(f"Found {agents_data.get('total', 0):,} agents in Dubai Marina\n")

    for agent in agents[:5]:
        name = agent.get("name", "N/A")
        agency = (agent.get("agency") or {}).get("name", "Independent")
        listings = agent.get("statistics", {}).get("adsCount", 0)
        print(f"{name}")
        print(f"  {agency} | {listings} listings")

    if not agents:
        return

    # Drill into the first agent.
    first = agents[0]
    agent_id = first.get("id") or first.get("externalID")
    if not agent_id:
        return

    print(f"\nDetails for {first.get('name')}:\n")
    details = client.agent_details(agent_id)
    print(f"  Languages: {', '.join(details.get('languages', []) or []) or 'not listed'}")
    print(f"  Experience: {details.get('experience', 'not listed')}")


if __name__ == "__main__":
    main()
