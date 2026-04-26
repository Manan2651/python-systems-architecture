inventory = {"laptops": 50, "monitors": 20, "keyboards": 100}

def process_transaction(item_id, quantity):
    if item_id in inventory:
        if quantity <= inventory[item_id]:
            inventory[item_id] -= quantity
            print(f"Success: You bought {quantity} {item_id}. Remaining stock: {inventory[item_id]}")
        else:
            print(f"Error: Not enough stock for {item_id}. We only have {inventory[item_id]} left.")
    else:
        print(f"Error: {item_id} does not exist in our system.")

# process_transaction("laptops", 5)
# process_transaction("monitors", 120)


#Day 2


incoming_orders = [
    {"item": "laptops", "qty": 10},
    {"item": "keyboards", "qty": 150},  # This should fail (only 100 in stock)
    {"item": "monitors", "qty": 5},
    {"item": "mouse", "qty": 2}         # This should fail (doesn't exist)
]

def process_batch(orders_list):
    for order in orders_list:
        if order["item"] in inventory:
            if order["qty"] <= inventory[order["item"]]:
                inventory[order["item"]] -= order["qty"]
                print(f"Success: You bought {order["qty"]} {order["item"]}. Remaining stock: {inventory[order["item"]]}")
            else:
                print(f"Error: Not enough stock for {order["item"]}. We only have {inventory[order["item"]]} left.")
        else:
            print(f"Error: {order["item"]} does not exist in our system.")

# process_batch(incoming_orders)


#Day 3

incoming_orders = [
    {"item": "laptops", "qty": 10},
    {"item": "keyboards", "qty": 150},  # This should fail (only 100 in stock)
    {"item": "monitors", "qty": 5},
    {"item": "mouse", "qty": 2}         # This should fail (doesn't exist)
]

def process_batch(orders_list):
    successful_orders = []
    failed_orders = []
    for order in orders_list:
        if order["item"] in inventory:
            if order["qty"] <= inventory[order["item"]]:
                inventory[order["item"]] -= order["qty"]
                print(f"Success: You bought {order["qty"]} {order["item"]}. Remaining stock: {inventory[order["item"]]}")
                successful_orders.append(order)
            else:
                print(f"Error: Not enough stock for {order["item"]}. We only have {inventory[order["item"]]} left.")
                failed_orders.append(order)
        else:
            print(f"Error: {order["item"]} does not exist in our system.")
            failed_orders.append(order)
    return {
        "success": successful_orders,
        "errors": failed_orders
    }

# final_receipt = process_batch(incoming_orders)
# print(final_receipt)


#Day 4
new_inventory = {"laptops": 50, "monitors": 20, "keyboards": 100, "webcams": 100, "cables": 100, "chargers": 100}
incoming_orders = [
    {"item": "laptops", "qty": 10},
    {"item": "keyboards", "qty": 150},  # This should fail (only 100 in stock)
    {"item": "monitors", "qty": 5},
    {"item": "mouse", "qty": 2},         # This should fail (doesn't exist)
    {"item": "cables"},                 # Missing 'qty' entirely
    {"item": "webcams", "qty": "two"},  # String instead of Integer
    {"item": "chargers", "qty": -5}     # Negative quantity
]

def process_batch(orders_list):
    successful_orders = []
    failed_orders = []
    for order in orders_list:
        item_name = order["item"]
        qty = order.get("qty")
        if qty is None or type(qty) is not int or qty <= 0 :
            print(f"Error: Invalid quantity for {item_name}")
            order["error_reason"] = "Invalid or missing quantity"
            failed_orders.append(order)
            continue
        if item_name not in new_inventory:
            print(f"Error: {item_name} does not exist in our system.")
            order["error_reason"] = "Item not found"
            failed_orders.append(order)
            continue
        if qty <= new_inventory[item_name]:
            new_inventory[item_name] -= qty
            print(f"Success: You bought {qty} {item_name}. Remaining stock: {new_inventory[item_name]}")
            successful_orders.append(order)
        else:
            print(f"Error: Not enough stock for {item_name}. We only have {new_inventory[item_name]} left.")
            order["error_reason"] = "Insufficient stock"
            failed_orders.append(order)
    return {
        "success": successful_orders,
        "errors": failed_orders
    }

final_receipt = process_batch(incoming_orders)
print(final_receipt)