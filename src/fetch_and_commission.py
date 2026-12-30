"""Fetch mock restaurant records, apply tiered commissions, and save to JSON."""
import json
import sys
from pathlib import Path

import requests

API_URL = "https://jsonplaceholder.typicode.com/posts?_limit=5"
OUTPUT_FILE = Path(__file__).resolve().parents[1] / "data" / "processed" / "records.json"
ORDER_AMOUNTS = [150, 200, 320, 500, 650, 1200]


def fetch_records(url):
    """Fetch records from the API, returning None on any failure."""
    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException as error:
        print(f"Error: Failed to connect to API ({url}): {error}")
        return None

    if response.status_code != 200:
        print(
            f"Error: API request failed with status code {response.status_code} "
            f"for {url}. Stopping execution."
        )
        return None

    return response.json()


def main():
    records = fetch_records(API_URL)
    if records is None:
        sys.exit(0)

    print("Fetched mock restaurant records:")
    for record in records:
        print(f"ID: {record['id']} | Title: {record['title']}")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2)
    print(f"\nSaved {len(records)} records to {OUTPUT_FILE}")

    # Tiered commission: 10% (<= 200), 15% (201-500), 20% (> 500)
    commissions = list(  # noqa: C417
        map(
            lambda amount: amount * (0.10 if amount <= 200 else 0.15 if amount <= 500 else 0.20),
            ORDER_AMOUNTS,
        )
    )

    print("\nOrder commissions:")
    for amount, commission in zip(ORDER_AMOUNTS, commissions):
        print(f"Order: Rs {amount:>7.2f} -> Commission: Rs {commission:>6.2f}")


if __name__ == "__main__":
    main()
