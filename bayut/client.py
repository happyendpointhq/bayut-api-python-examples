"""
Minimal client for the Bayut Property Data API.

Handles auth, retries, rate limiting, and error reporting so the example
scripts stay readable.

    from bayut import BayutClient

    client = BayutClient()
    data = client.search_properties(purpose="for-sale", location_id="5003")
"""

import os
import time

import requests

BASE_URL = "https://uae-real-estate3.p.rapidapi.com"
API_HOST = "uae-real-estate3.p.rapidapi.com"


class BayutAPIError(Exception):
    """Raised when the API returns an error that retrying will not fix."""


def title_of(obj, lang="en"):
    """
    Read a title from either response shape.

    /search-property returns {"title": {"en": "..."}} while /property-details
    returns {"title": "..."} with translations in title_l1 through title_l14.
    Handle both so callers do not have to care which endpoint produced the row.
    """
    title = obj.get("title")
    if isinstance(title, dict):
        return title.get(lang) or next(iter(title.values()), "")
    return title or ""


def amenity_names(details):
    """
    Flatten the grouped amenities on a property-details response.

    Amenities arrive as groups ("Health and Fitness") each holding a nested list
    of the actual amenities ("Gym or Health Club"). Returning the group names
    alone, which is the obvious mistake, tells you almost nothing.
    """
    names = []
    for group in details.get("amenities") or []:
        for amenity in group.get("amenities") or []:
            text = amenity.get("text")
            if text:
                names.append(text)
    return names


def location_path(obj, separator=" > "):
    """
    Render the location hierarchy as a readable path.

    location is a list ordered by level: country, city, community, building.
    """
    parts = [
        loc.get("name", "")
        for loc in sorted(obj.get("location") or [], key=lambda x: x.get("level", 0))
    ]
    return separator.join(p for p in parts if p)


class BayutClient:
    # /property-details is markedly slower than the search endpoints, routinely
    # over 30 seconds, so it gets its own budget rather than the shared default.
    SLOW_ENDPOINTS = {"/property-details"}
    SLOW_TIMEOUT = 60

    def __init__(self, api_key=None, timeout=20, max_retries=3):
        self.api_key = api_key or os.getenv("RAPIDAPI_KEY")
        if not self.api_key:
            raise BayutAPIError(
                "No API key. Set RAPIDAPI_KEY in your environment or pass api_key=. "
                "Get a key at https://rapidapi.com/happyendpoint/api/uae-real-estate3/"
            )
        self.timeout = timeout
        self.max_retries = max_retries
        self.session = requests.Session()
        self.session.headers.update(
            {"x-rapidapi-host": API_HOST, "x-rapidapi-key": self.api_key}
        )

    def get(self, path, **params):
        """GET a path, retrying on rate limits and transient failures."""
        params = {k: v for k, v in params.items() if v is not None}
        url = f"{BASE_URL}{path}"
        timeout = max(self.timeout, self.SLOW_TIMEOUT) if path in self.SLOW_ENDPOINTS else self.timeout

        for attempt in range(self.max_retries):
            try:
                r = self.session.get(url, params=params, timeout=timeout)
            except requests.exceptions.Timeout:
                if attempt == self.max_retries - 1:
                    raise BayutAPIError(
                        f"Timed out after {self.max_retries} attempts: {path} "
                        f"(timeout={timeout}s). Try a larger timeout=."
                    )
                time.sleep(2**attempt)
                continue

            if r.status_code == 429:
                # Rate limited. Back off exponentially and try again.
                time.sleep(2**attempt)
                continue

            if r.status_code == 401:
                raise BayutAPIError(
                    "401 Unauthorized. Check RAPIDAPI_KEY and that you are subscribed "
                    "to the API on RapidAPI."
                )

            if r.status_code == 403:
                raise BayutAPIError(
                    "403 Forbidden. This usually means your RapidAPI plan does not "
                    "include this endpoint, or your quota is exhausted."
                )

            if r.status_code == 400:
                raise BayutAPIError(f"400 Bad request for {path}: {r.text[:300]}")

            r.raise_for_status()
            return r.json().get("data", {})

        raise BayutAPIError(f"Rate limited after {self.max_retries} attempts: {path}")

    # Locations

    def autocomplete(self, query, langs="en"):
        """Find location IDs by name. Every search endpoint needs one of these."""
        return self.get("/autocomplete", query=query, langs=langs)

    # Properties

    def search_properties(
        self,
        purpose="for-sale",
        location_id=None,
        property_type=None,
        rooms=None,
        price_min=None,
        price_max=None,
        page=1,
        sort_order="popular",
        langs="en",
    ):
        return self.get(
            "/search-property",
            purpose=purpose,
            location_ids=location_id,
            property_type=property_type,
            rooms=rooms,
            price_min=price_min,
            price_max=price_max,
            page=page,
            sort_order=sort_order,
            langs=langs,
        )

    def property_details(self, external_id, langs="en"):
        return self.get("/property-details", external_id=external_id, langs=langs)

    def search_new_projects(
        self,
        location_id=None,
        property_type="residential",
        completion_percentage=None,
        pre_handover_payment=None,
        price_max=None,
        page=1,
        sort_order="latest",
    ):
        return self.get(
            "/search-new-projects",
            location_ids=location_id,
            property_type=property_type,
            completion_percentage=completion_percentage,
            pre_handover_payment=pre_handover_payment,
            price_max=price_max,
            page=page,
            sort_order=sort_order,
        )

    # Transactions

    def transactions(
        self,
        purpose="for-sale",
        location_id=None,
        time_period="12m",
        category="residential",
        page=1,
        sort="date_desc",
    ):
        return self.get(
            "/transactions",
            purpose=purpose,
            location_ids=location_id,
            time_period=time_period,
            category_ids=category,
            page=page,
            sort=sort,
        )

    # Agents and agencies

    def search_agents(self, location_id, purpose="for-sale", category="residential", page=1):
        return self.get(
            "/agent-search",
            location_ids=location_id,
            purpose=purpose,
            category=category,
            page=page,
            langs="en",
        )

    def agent_details(self, agent_id):
        return self.get("/agent-details", agent_id=agent_id, langs="en")

    def agent_properties(self, owner_id, page=1):
        return self.get("/agent-properties", owner_id=owner_id, page=page, langs="en")

    def search_agencies(self, location_id, page=1):
        return self.get("/agency-search", location_ids=location_id, page=page, langs="en")

    def agency_details(self, agency_id):
        return self.get("/agency-details", agency_id=agency_id, langs="en")

    # Reference data

    def amenities(self, query=None):
        return self.get("/amenities-search", query=query)

    # Helpers

    def iter_all_properties(self, delay=0.5, max_pages=None, **search_kwargs):
        """
        Yield every property across all pages of a search.

        Set max_pages when you only want a sample. delay keeps you inside the
        rate limit on smaller RapidAPI plans.
        """
        page = 1
        while True:
            data = self.search_properties(page=page, **search_kwargs)
            properties = data.get("properties", [])
            if not properties:
                return

            for prop in properties:
                yield prop

            total_pages = data.get("totalPages", 1)
            if max_pages:
                total_pages = min(total_pages, max_pages)
            if page >= total_pages:
                return

            page += 1
            time.sleep(delay)
