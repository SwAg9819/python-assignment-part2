# ============================================================
# Part 2 — Restaurant Menu & Order Management System
# Builds a system using lists, dicts, and nested combinations.
# ============================================================

import copy  # needed for deep copy in Task 3

# ----------- PROVIDED DATA (do not modify) -----------

menu = {
    "Paneer Tikka":    {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":   {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":        {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken":  {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":       {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":     {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":     {"category": "Mains",     "price": 40.0,  "available": True},
    "Gulab Jamun":     {"category": "Desserts",  "price": 90.0,  "available": True},
    "Rasgulla":        {"category": "Desserts",  "price": 80.0,  "available": True},
    "Ice Cream":       {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":    {"stock": 10, "reorder_level": 3},
    "Chicken Wings":   {"stock": 8,  "reorder_level": 2},
    "Veg Soup":        {"stock": 15, "reorder_level": 5},
    "Butter Chicken":  {"stock": 12, "reorder_level": 4},
    "Dal Tadka":       {"stock": 20, "reorder_level": 5},
    "Veg Biryani":     {"stock": 6,  "reorder_level": 3},
    "Garlic Naan":     {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":     {"stock": 5,  "reorder_level": 2},
    "Rasgulla":        {"stock": 4,  "reorder_level": 3},
    "Ice Cream":       {"stock": 7,  "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],            "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],                "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],          "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],               "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],             "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],               "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],          "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],             "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"],   "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],            "total": 270.0},
    ],
}


# ---------------------- TASK 1 ----------------------
# Explore the Menu (5 marks)
# Print the full menu grouped by category, then some stats.
# ----------------------------------------------------

print("=" * 50)
print("TASK 1 — Explore the Menu")
print("=" * 50)

# first, figure out all unique categories
categories = []
for item_name, details in menu.items():
    if details["category"] not in categories:
        categories.append(details["category"])

# now loop through each category and print matching items
for cat in categories:
    print(f"\n===== {cat} =====")
    for item_name, details in menu.items():
        if details["category"] == cat:
            # show availability status
            status = "[Available]" if details["available"] else "[Unavailable]"
            print(f"  {item_name:<18} ₹{details['price']:<10.2f} {status}")

# menu stats using dictionary methods
total_items = len(menu)
available_items = sum(1 for d in menu.values() if d["available"])

# most expensive item — loop through and track
most_expensive_name = ""
most_expensive_price = 0
for name, details in menu.items():
    if details["price"] > most_expensive_price:
        most_expensive_price = details["price"]
        most_expensive_name = name

# items under ₹150
print(f"\n--- Menu Statistics ---")
print(f"  Total items on menu   : {total_items}")
print(f"  Available items       : {available_items}")
print(f"  Most expensive item   : {most_expensive_name} (₹{most_expensive_price})")

print(f"\n  Items priced under ₹150:")
for name, details in menu.items():
    if details["price"] < 150:
        print(f"    {name} — ₹{details['price']}")


# ---------------------- TASK 2 ----------------------
# Cart Operations (8 marks)
# Simulate adding, removing, updating items in a cart.
# ----------------------------------------------------

print("\n" + "=" * 50)
print("TASK 2 — Cart Operations")
print("=" * 50)

cart = []

# helper function to add an item to the cart
def add_to_cart(item_name, quantity):
    """Add an item to the cart. Checks menu existence and availability."""
    # check if the item exists in the menu at all
    if item_name not in menu:
        print(f"  ✗ '{item_name}' does not exist in the menu.")
        return

    # check if the item is available
    if not menu[item_name]["available"]:
        print(f"  ✗ '{item_name}' exists but is currently unavailable.")
        return

    # check if the item is already in the cart
    for entry in cart:
        if entry["item"] == item_name:
            # just increase the quantity instead of duplicating
            entry["quantity"] += quantity
            print(f"  ✓ Updated '{item_name}' quantity to {entry['quantity']}")
            print_cart()
            return

    # new item — add to cart
    cart.append({
        "item": item_name,
        "quantity": quantity,
        "price": menu[item_name]["price"]
    })
    print(f"  ✓ Added '{item_name}' x{quantity} to cart")
    print_cart()

# helper function to remove an item from the cart
def remove_from_cart(item_name):
    """Remove an item from the cart by name."""
    for i, entry in enumerate(cart):
        if entry["item"] == item_name:
            cart.pop(i)
            print(f"  ✓ Removed '{item_name}' from cart")
            print_cart()
            return
    print(f"  ✗ '{item_name}' is not in the cart.")

# helper function to update quantity
def update_quantity(item_name, new_qty):
    """Update the quantity of an item already in the cart."""
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] = new_qty
            print(f"  ✓ Updated '{item_name}' quantity to {new_qty}")
            print_cart()
            return
    print(f"  ✗ '{item_name}' is not in the cart.")

# helper to print current cart state
def print_cart():
    """Print the current cart contents."""
    if not cart:
        print("  Cart is empty.")
        return
    print("  Current Cart:")
    for entry in cart:
        total = entry["quantity"] * entry["price"]
        print(f"    {entry['item']:<18} x{entry['quantity']}  ₹{total:.2f}")

# now simulate the required sequence of operations
print("\nStep 1: Add 'Paneer Tikka' x 2")
add_to_cart("Paneer Tikka", 2)

print("\nStep 2: Add 'Gulab Jamun' x 1")
add_to_cart("Gulab Jamun", 1)

print("\nStep 3: Add 'Paneer Tikka' x 1 (should update, not duplicate)")
add_to_cart("Paneer Tikka", 1)

print("\nStep 4: Try to add 'Mystery Burger' (not in menu)")
add_to_cart("Mystery Burger", 1)

print("\nStep 5: Try to add 'Chicken Wings' (unavailable)")
add_to_cart("Chicken Wings", 1)

print("\nStep 6: Remove 'Gulab Jamun'")
remove_from_cart("Gulab Jamun")

# print final order summary with GST
print("\n========== Order Summary ==========")
subtotal = 0
for entry in cart:
    line_total = entry["quantity"] * entry["price"]
    subtotal += line_total
    print(f"  {entry['item']:<18} x{entry['quantity']}    ₹{line_total:.2f}")

print("  " + "-" * 36)
gst = round(subtotal * 0.05, 2)
total_payable = round(subtotal + gst, 2)
print(f"  {'Subtotal:':<28} ₹{subtotal:.2f}")
print(f"  {'GST (5%):':<28} ₹{gst:.2f}")
print(f"  {'Total Payable:':<28} ₹{total_payable:.2f}")
print("=" * 38)


# ---------------------- TASK 3 ----------------------
# Inventory Tracker with Deep Copy (6 marks)
# Deep copy, simulate order fulfilment, reorder alerts.
# ----------------------------------------------------

print("\n" + "=" * 50)
print("TASK 3 — Inventory Tracker with Deep Copy")
print("=" * 50)

# 1. deep copy the inventory so we have a backup
inventory_backup = copy.deepcopy(inventory)

# let me demonstrate that the deep copy works properly
# I'll change one value in inventory and show that backup is unaffected
print("\nDemonstrating deep copy:")
print(f"  Before change — inventory['Paneer Tikka']['stock']  = {inventory['Paneer Tikka']['stock']}")
print(f"  Before change — backup['Paneer Tikka']['stock']     = {inventory_backup['Paneer Tikka']['stock']}")

# temporarily change inventory to prove deep copy independence
inventory["Paneer Tikka"]["stock"] = 999
print(f"  After changing inventory — inventory stock = {inventory['Paneer Tikka']['stock']}")
print(f"  After changing inventory — backup stock    = {inventory_backup['Paneer Tikka']['stock']}")
print("  ✓ Backup is unaffected — deep copy confirmed!")

# restore inventory back to original state using the backup
inventory["Paneer Tikka"]["stock"] = inventory_backup["Paneer Tikka"]["stock"]
print(f"  Restored inventory stock back to {inventory['Paneer Tikka']['stock']}")

# 2. simulate order fulfilment — deduct from the final cart (Task 2)
print("\nSimulating order fulfilment from cart:")
for entry in cart:
    item_name = entry["item"]
    qty_needed = entry["quantity"]

    if item_name in inventory:
        current_stock = inventory[item_name]["stock"]
        if current_stock >= qty_needed:
            inventory[item_name]["stock"] -= qty_needed
            print(f"  ✓ {item_name}: deducted {qty_needed}, remaining stock = {inventory[item_name]['stock']}")
        else:
            # not enough stock — deduct what we can
            print(f"  ⚠ {item_name}: only {current_stock} in stock, needed {qty_needed}. Deducting {current_stock}.")
            inventory[item_name]["stock"] = 0

# 3. check for reorder alerts after deduction
print("\nReorder Alerts:")
alert_found = False
for item_name, details in inventory.items():
    if details["stock"] <= details["reorder_level"]:
        alert_found = True
        print(f"  ⚠ Reorder Alert: {item_name} — Only {details['stock']} unit(s) left (reorder level: {details['reorder_level']})")

if not alert_found:
    print("  No items need reordering right now.")

# 4. print both inventory and backup to show they differ
print("\nFinal inventory vs backup (showing differences):")
for item_name in inventory:
    current = inventory[item_name]["stock"]
    backup = inventory_backup[item_name]["stock"]
    marker = " ← changed" if current != backup else ""
    print(f"  {item_name:<18} stock: {current:>3} (backup: {backup:>3}){marker}")


# ---------------------- TASK 4 ----------------------
# Daily Sales Log Analysis (6 marks)
# Revenue per day, best-selling day, most ordered item.
# ----------------------------------------------------

print("\n" + "=" * 50)
print("TASK 4 — Daily Sales Log Analysis")
print("=" * 50)

# 1. total revenue per day
print("\nRevenue per day:")
daily_revenue = {}
for date, orders in sales_log.items():
    day_total = sum(order["total"] for order in orders)
    daily_revenue[date] = day_total
    print(f"  {date}: ₹{day_total:.2f}")

# 2. best-selling day (highest total revenue)
best_day = max(daily_revenue, key=daily_revenue.get)
print(f"\nBest-selling day: {best_day} (₹{daily_revenue[best_day]:.2f})")

# 3. most ordered item across all days
# count how many individual orders each item appeared in
item_order_count = {}
for date, orders in sales_log.items():
    for order in orders:
        for item in order["items"]:
            if item in item_order_count:
                item_order_count[item] += 1
            else:
                item_order_count[item] = 1

most_ordered = max(item_order_count, key=item_order_count.get)
print(f"Most ordered item: {most_ordered} (appeared in {item_order_count[most_ordered]} orders)")

# 4. add a new day to the sales log
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 450.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"],                     "total": 260.0},
]

# reprint the revenue table and best-selling day with the new data
print("\n--- After adding 2025-01-05 ---")
print("\nUpdated revenue per day:")
daily_revenue = {}
for date, orders in sales_log.items():
    day_total = sum(order["total"] for order in orders)
    daily_revenue[date] = day_total
    print(f"  {date}: ₹{day_total:.2f}")

best_day = max(daily_revenue, key=daily_revenue.get)
print(f"\nUpdated best-selling day: {best_day} (₹{daily_revenue[best_day]:.2f})")

# 5. numbered list of all orders using enumerate
print("\nAll orders (numbered):")
order_num = 1
for date, orders in sales_log.items():
    for order in orders:
        items_str = ", ".join(order["items"])
        print(f"  {order_num:>3}. [{date}] Order #{order['order_id']} — ₹{order['total']:.2f} — Items: {items_str}")
        order_num += 1

print("\n" + "=" * 50)
print("All tasks completed!")
print("=" * 50)
