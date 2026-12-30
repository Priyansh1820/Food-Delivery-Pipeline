"""Task 4: class-based order records with JSON persistence."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "processed" / "records.json"


class Order:
    def __init__(self, order_id, restaurant_name, amount, delivery_time_minutes, is_delivered):
        self.order_id = order_id
        self.restaurant_name = restaurant_name
        self.amount = amount
        self.delivery_time_minutes = delivery_time_minutes
        self.is_delivered = is_delivered

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "restaurant_name": self.restaurant_name,
            "amount": self.amount,
            "delivery_time_minutes": self.delivery_time_minutes,
            "is_delivered": self.is_delivered,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(**data)


def save_records(records, filepath):
    try:
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as file:
            json.dump([order.to_dict() for order in records], file, indent=4)
        print(f"Saved {len(records)} records to {Path(filepath).name}")
    except Exception as error:
        print(f"Could not save records: {error}")
    finally:
        print("Operation complete")


def load_records(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            records = [Order.from_dict(item) for item in json.load(file)]
        print(f"Loaded {len(records)} records from {Path(filepath).name}")
        return records
    except FileNotFoundError:
        print(f"{Path(filepath).name} not found, returning an empty list")
        return []
    except Exception as error:
        print(f"Could not load records: {error}")
        return []
    finally:
        print("Operation complete")


if __name__ == "__main__":
    orders = [
        Order("O101", "Spice Villa", 450.0, 32, True),
        Order("O102", "Pizza Palace", 820.5, 41, True),
        Order("O103", "Dosa Corner", 300.0, 27, False),
    ]
    save_records(orders, DATA_FILE)
    for order in load_records(DATA_FILE):
        print(order.to_dict())
    print("\nMissing file test:")
    print(load_records(DATA_FILE.with_name("missing.json")))
