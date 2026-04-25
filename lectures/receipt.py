### Grocery Bill Receipt ###

Grocery = {
    'milk': 50.63,
    'bottles': 89.33,
    'cake': 463.22,
    'apples': 100.32,
    'banana': 288.0
}

print("=" * 40)
print("          GROCERY STORE RECEIPT")
print("=" * 40)
print("\nItem".ljust(20) + "Price (Rs)")
print("-" * 40)

for item, price in Grocery.items():
    print(f"{item.title():<20} {price:>10.2f}")

print("-" * 40)

total = sum(Grocery.values())
print(f"{'Total Cost:':<25} Rs {total:>10.2f}")

tax = total * 0.16
print(f"{'Tax (16%):':<25} Rs {tax:>10.2f}")

discount = tax * 0.05
print(f"{'Discount (5% of tax):':<25} Rs {discount:>10.2f}")

grand_total = total + tax - discount
print("-" * 40)
print(f"{'Subtotal (After Tax & Discount):':<25} Rs {grand_total:>10.2f}")
print("=" * 40)
print("         THANK YOU FOR SHOPPING ")
print("=" * 40)
