"""Task 2: clean and validate raw food delivery records."""

raw_names = ["  spice   VILLA ", "PIZZA_palace", "   ", "biryani-HOUSE  ",
             "12345", "  green LEAF cafe", "", "Dosa corner", "  BURGER_point ", "tandoori NIGHTS"]
raw_amounts = ["Rs 150", "200.50", "Rs 90", "Rs. 320", "100",
               "₹275.75", "Rs 50", "Rs 1,200", "180", "Rs 410.25"]

valid_records = []
skipped = 0
running_total = 0.0

for position, (name, amount_text) in enumerate(zip(raw_names, raw_amounts), start=1):
    cleaned = name.replace("_", " ").replace("-", " ").strip()
    cleaned = " ".join(cleaned.split())  # collapse repeated spaces

    if not cleaned:
        print(f"Record {position}: skipped (empty name)")
        skipped += 1
        continue
    if cleaned.replace(" ", "").replace(".", "").isdigit():
        print(f"Record {position}: skipped (numeric name '{cleaned}')")
        skipped += 1
        continue

    number_text = (amount_text.replace("Rs.", "").replace("Rs", "")
                   .replace("₹", "").replace(",", "").strip())
    amount = float(number_text)
    running_total += amount
    cleaned = cleaned.title()
    valid_records.append((cleaned, amount))
    print(f"Record {position}: {cleaned:<18} Rs {amount:>8.2f} | running total Rs {running_total:>8.2f}")

print("\n===== SUMMARY =====")
for name, amount in valid_records:
    print(f"{name:<18} Rs {amount:>8.2f}")
print(f"Total valid records : {len(valid_records)}")
print(f"Total skipped       : {skipped}")
print(f"Running total       : Rs {running_total:.2f}")