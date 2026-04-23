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
process_transaction("laptops", 5)
process_transaction("monitors", 120)