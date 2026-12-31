inventory = [
    {"name": "Tinned Beans", "category": "Canned Goods", "quantity": 12, "expiry_date": "01-06-2027"},
    {"name": "Pasta (500g)", "category": "Dry Goods", "quantity": 3, "expiry_date": "15-09-2027"},
    {"name": "UHT Milk (1L)", "category": "Dairy", "quantity": 2, "expiry_date": "10-02-2027"},
    {"name": "Rice (1kg)", "category": "Dry Goods", "quantity": 8, "expiry_date": "20-01-2028"},
    {"name": "Soup Cans", "category": "Canned Goods", "quantity": 4, "expiry_date": "05-04-2027"}
]

def add_item(name, category, quantity, expiry_date):
    for item in inventory:
        if item["name"].lower() == name.lower():
            item["quantity"] += quantity
            print(f"Updated {item['name']} -> new quantity: {item['quantity']}")
            return
    inventory.append({
        "name": name,
        "category":category,
        "quantity": quantity,
        "expiry_date": expiry_date,
    })
    print(f"Added {name} (x{quantity})")

def update_quantity(name, new_quantity):
    for item in inventory:
        if item["name"].lower() == name.lower():
            item["quantity"] = new_quantity
            print(f"Set {item['name']} quantity to {new_quantity}")
            return
    print(f"Item '{name}' not found")

def show_low_stock(threshold=5):
    print(f"\n--- Low Stock Alert (under {threshold}) ---")
    found = False
    for item in inventory:
        if item["quantity"] < threshold:
            print(f"- {item['name']} ({item['category']}): {item['quantity']} left | Expires: {item['expiry_date']}")
            found = True
    if not found:
        print("All items are well stocked!")

#TEST
show_low_stock()
add_item("Tea Bags (80 pack)", "Beverage", 2, "01-12-2027")
update_quantity("Pasta (500g)", 10)
show_low_stock()

#Tiny Mini-Challenge
def total_items():
    total = 0
    for item in inventory:
        total += item["quantity"]
    print(f"Total items in stock: {total}")

total_items()