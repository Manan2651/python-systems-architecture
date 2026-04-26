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

final_receipt = process_batch(incoming_orders)
print(final_receipt)