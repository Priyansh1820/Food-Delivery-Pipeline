"""Task 3: tiered commission using map, filter and reduce."""
from functools import reduce

restaurants = [
    {"id": 1, "name": "Spice Villa", "amount": 150.00},
    {"id": 2, "name": "Pizza Palace", "amount": 420.50},
    {"id": 3, "name": "Biryani House", "amount": 780.00},
    {"id": 4, "name": "Green Leaf Cafe", "amount": 200.00},
    {"id": 5, "name": "Dosa Corner", "amount": 560.75},
    {"id": 6, "name": "Burger Point", "amount": 500.00},
]
THRESHOLD = 40.0


def calculate_fee(amount):
    """5% up to Rs 200, 10% above 200 up to 500, 15% above 500."""
    if amount <= 200:
        rate = 0.05
    elif amount <= 500:
        rate = 0.10
    else:
        rate = 0.15
    return amount * rate


with_fees = list(map(lambda r: {**r, "fee": calculate_fee(r["amount"])}, restaurants))

print("All records")
for r in with_fees:
    print(f"{r['id']}  {r['name']:<16} amount Rs {r['amount']:>7.2f}  fee Rs {r['fee']:>6.2f}")

audit = list(filter(lambda r: r["fee"] > THRESHOLD, with_fees))
print(f"\nAUDIT: fee above Rs {THRESHOLD:.2f}")
for r in audit:
    print(f"AUDIT -> {r['name']:<16} fee Rs {r['fee']:.2f}")

total_fee = reduce(lambda total, r: total + r["fee"], with_fees, 0.0)
print(f"\nTotal fee: Rs {total_fee:.2f}")
