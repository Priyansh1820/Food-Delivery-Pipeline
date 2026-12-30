"""Food Delivery Live Data Pipeline - console tool."""
import json
import math
from pathlib import Path

import requests

API_URL = "https://jsonplaceholder.typicode.com/posts?_limit=10"
DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "processed" / "records.json"
THRESHOLD = 40.0


class Order:
    def __init__(self, id, name, amount, is_delivered=False):
        self.id = id
        self.name = name
        self.amount = amount
        self.is_delivered = is_delivered

    def to_dict(self):
        return {"id": self.id, "name": self.name, "amount": self.amount,
                "is_delivered": self.is_delivered}

    @classmethod
    def from_dict(cls, data):
        return cls(data["id"], data["name"], float(data["amount"]), data["is_delivered"])

    def __str__(self):
        status = "Delivered" if self.is_delivered else "Pending"
        return f"{self.id:>4} | {self.name[:40]:<40} | Rs {self.amount:>8.2f} | {status}"


def fetch_data(records):
    try:
        response = requests.get(API_URL, timeout=10)
        if response.status_code != 200:
            print(f"API error: status {response.status_code}. Fetch skipped.")
            return
        # The API has no amount field, so a mock amount is derived from the id.
        fetched = [Order(item["id"], item["title"], 100.0 + item["id"] * 60)
                   for item in response.json()]
    except requests.RequestException as error:
        print(f"Network error: {error}. Fetch skipped.")
        return
    except (ValueError, KeyError, TypeError):
        print("The API returned unexpected data. Fetch skipped.")
        return

    existing = {order.id for order in records}
    records.extend(order for order in fetched if order.id not in existing)
    for order in fetched:
        print(order)


def ask_number(prompt, cast, minimum):
    while True:
        try:
            value = cast(input(prompt).strip())
            if math.isfinite(value) and value >= minimum:
                return value
            print(f"Enter a number of at least {minimum}.")
        except ValueError:
            print("Invalid input: please enter a number.")


def add_restaurant(records):
    # IDs from 101 upwards cannot clash with the API's IDs 1-10.
    while True:
        new_id = ask_number("ID (101 or higher): ", int, 101)
        if all(order.id != new_id for order in records):
            break
        print("That ID already exists.")
    name = input("Restaurant name: ").strip()
    while not name:
        name = input("Name cannot be empty. Restaurant name: ").strip()
    amount = ask_number("Amount (Rs): ", float, 1)
    answer = input("Delivered? (y/n): ").strip().lower()
    while answer not in ("y", "n"):
        answer = input("Please type y or n: ").strip().lower()
    records.append(Order(new_id, name, amount, answer == "y"))
    print("Restaurant added.")


def calculate_fee(amount):
    if amount <= 200:
        return amount * 0.05
    if amount <= 500:
        return amount * 0.10
    return amount * 0.15


def show_commission(records):
    if not records:
        print("No records yet. Fetch, add or load some first.")
        return
    fees = list(map(lambda o: (o, calculate_fee(o.amount)), records))
    for order, fee in fees:
        print(f"{order}  | fee Rs {fee:.2f}")
    print(f"\nFees above Rs {THRESHOLD:.2f}:")
    for order, fee in filter(lambda pair: pair[1] > THRESHOLD, fees):
        print(f"  {order.id}: Rs {fee:.2f}")
    print(f"Total commission: Rs {sum(fee for _, fee in fees):.2f}")


def save_records(records):
    if not records:
        print("Nothing to save. The existing file was left unchanged.")
        return
    try:
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        temp = DATA_FILE.with_suffix(".tmp")
        with open(temp, "w", encoding="utf-8") as file:
            json.dump([order.to_dict() for order in records], file, indent=4)
        temp.replace(DATA_FILE)
        print(f"Saved {len(records)} records.")
    except OSError as error:
        print(f"Save failed: {error}")


def load_records(records):
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            loaded = [Order.from_dict(item) for item in json.load(file)]
    except FileNotFoundError:
        print("No saved file yet.")
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Load failed, records in memory unchanged: {error!r}")
    else:
        records[:] = loaded
        print(f"Loaded {len(records)} records.")
        for order in records:
            print(order)


def main():
    records = []
    while True:
        print("\n1. Fetch live data\n2. Add new restaurant\n3. Calculate commission"
              "\n4. Save / load records\n5. Exit")
        choice = input("Choose 1-5: ").strip()
        if choice == "1":
            fetch_data(records)
        elif choice == "2":
            add_restaurant(records)
        elif choice == "3":
            show_commission(records)
        elif choice == "4":
            action = input("Type s to save or l to load: ").strip().lower()
            if action == "s":
                save_records(records)
            elif action == "l":
                load_records(records)
            else:
                print("Invalid option.")
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
