#Campus Coffee Shop Ordering System - Console Prototype
#Lara Souza Racz

EXTRA_SHOT_PRICE = 1.00

menu = [
    {
        "name": "Caramel Frappuccino",
        "price": 4.75,
        "ingredients": ["Espresso", "Milk", "Ice", "Caramel Syrup", "Whipped Cream"],
        "available": True,
        "allow_dirty": False,
    },
    {
        "name": "Vanilla Cold Foam Matcha",
        "price": 5.00,
        "ingredients": ["Matcha Powder", "Milk", "Ice", "Vanilla Cold Foam"],
        "available": True,
        "allow_dirty": False,
    },
    {
        "name": "Chai Latte",
        "price": 4.25,
        "ingredients": ["Chai Concentrate", "Steamed Milk"],
        "available": True,
        "allow_dirty": True,
    },
    {
        "name": "Lavender Cold Brew",
        "price": 4.50,
        "ingredients": ["Cold Brew Coffee", "Ice", "Lavender Syrup"],
        "available": True,
        "allow_dirty": False,
    },
    {
        "name": "Regular Latte",
        "price": 4.25,
        "ingredients": ["Espresso", "Steamed Milk"],
        "available": True,
        "allow_dirty": False,
    },
]

order_queue = []
completed_orders = []


def get_valid_int(prompt):
    while True:
        user_input = input(prompt).strip()
        if user_input.isdigit():
            return int(user_input)
        print("Invalid input. Please enter a valid number.")


def ask_dirty_chai():
    while True:
        choice = input(
            f"Make it a Dirty Chai with an extra shot of espresso (+${EXTRA_SHOT_PRICE:.2f})? (y/n): "
        ).strip().lower()
        if choice in ("y", "yes"):
            return True
        if choice in ("n", "no"):
            return False
        print("Please enter 'y' or 'n'.")


def build_order_item(base_item, is_dirty=False):
    name = base_item["name"]
    price = base_item["price"]
    ingredients = list(base_item["ingredients"])

    if is_dirty:
        name = f"Dirty {name} (+1 Espresso Shot)"
        price += EXTRA_SHOT_PRICE
        ingredients.append("Extra Espresso Shot")

    return {
        "name": name,
        "price": price,
        "ingredients": ingredients,
    }


def customer_mode():
    print("\n~~~~CUSTOMER ORDERING~~~~")
    available_items = [item for item in menu if item["available"]]

    if not available_items:
        print("Sorry, no drinks are currently available.")
        return

    cart = []
    while True:
        print("\nAvailable Menu:")
        for index, item in enumerate(available_items, start=1):
            extra_note = f" (Option: Dirty +${EXTRA_SHOT_PRICE:.2f})" if item.get("allow_dirty") else ""
            print(f"{index}. {item['name']} - ${item['price']:.2f}{extra_note}")
        print("0. Complete Order")

        choice = get_valid_int("Select a drink number (or 0 to complete order): ")

        if choice == 0:
            if not cart:
                print("Your order is empty. Please select at least one drink before completing.")
                continue
            break
        elif 1 <= choice <= len(available_items):
            selected = available_items[choice - 1]
            is_dirty = ask_dirty_chai() if selected.get("allow_dirty") else False
            cart_item = build_order_item(selected, is_dirty=is_dirty)
            cart.append(cart_item)
            print(f"Added {cart_item['name']} to your order.")
        else:
            print("Invalid selection, please try again.")

    total = sum(item["price"] for item in cart)
    print("\n~~~~ORDER SUMMARY~~~~")
    for item in cart:
        print(f"- {item['name']}: ${item['price']:.2f}")
    print(f"Total Cost: ${total:.2f}")
    print("Payment Options: Pay in person at pickup (Cash or Card).")

    #Edge case
    while True:
        customer_name = input("Please enter your name for pickup: ").strip()
        if customer_name:
            break
        print("Error: Order name cannot be blank. Please enter a valid name.")

    order = {
        "customer_name": customer_name,
        "items": cart,
        "total": total,
        "status": "In Queue",
    }
    order_queue.append(order)
    print(f"\nThank you, {customer_name}! Your order has been sent to the shop.")


def barista_mode():
    print("\n~~~~BARISTA QUEUE~~~~")
    if not order_queue:
        print("No pending orders in the queue.")
        return

    current_order = order_queue[0]
    remaining = len(order_queue) - 1
    print(f"Current Order for: {current_order['customer_name']} (Orders waiting after this: {remaining})")

    for item in current_order["items"]:
        ingredients_str = ", ".join(item["ingredients"])
        print(f"- {item['name']} | Ingredients needed: {ingredients_str}")

    action = input("\nType 'done' to mark this order as Done (or press Enter to return): ").strip().lower()
    if action == "done":
        finished = order_queue.pop(0)
        finished["status"] = "Done"
        completed_orders.append(finished)
        print(f"Notification: Order for {finished['customer_name']} is DONE and ready for pickup!")
        if order_queue:
            print(f"Next order up: {order_queue[0]['customer_name']}")
        else:
            print("No pending orders remaining.")


def manager_mode():
    while True:
        print("\n~~~~MANAGER DASHBOARD~~~~")
        print("1. View Queue & Completed Order Counts")
        print("2. Edit Menu / Toggle Item Availability (Inventory)")
        print("3. Add New Seasonal Drink")
        print("0. Back to Main Menu")

        choice = get_valid_int("Choose an option: ")

        if choice == 1:
            print(f"\nOrders currently in queue: {len(order_queue)}")
            print(f"Orders completed today: {len(completed_orders)}")

        elif choice == 2:
            print("\nCurrent Menu Items:")
            for index, item in enumerate(menu, start=1):
                status = "Available" if item["available"] else "Out of Stock"
                print(f"{index}. {item['name']} (${item['price']:.2f}) - [{status}]")

            item_num = get_valid_int("Enter item number to toggle availability (0 to cancel): ")
            if item_num == 0:
                continue
            elif 1 <= item_num <= len(menu):
                menu[item_num - 1]["available"] = not menu[item_num - 1]["available"]
                new_status = "Available" if menu[item_num - 1]["available"] else "Out of Stock"
                print(f"{menu[item_num - 1]['name']} is now marked as: {new_status}")
            else:
                print("Invalid selection, please try again.")

        elif choice == 3:
            name = input("Enter new drink name: ").strip()
            if not name:
                print("Drink name cannot be blank.")
                continue
            try:
                price = float(input("Enter drink price (e.g., 4.50): ").strip())
                if price <= 0:
                    print("Price must be greater than 0.")
                    continue
            except ValueError:
                print("Invalid price entered.")
                continue

            ingredients_raw = input("Enter ingredients separated by commas: ").strip()
            ingredients = [ing.strip() for ing in ingredients_raw.split(",") if ing.strip()]
            if not ingredients:
                ingredients = ["Standard House Ingredients"]

            menu.append({
                "name": name,
                "price": price,
                "ingredients": ingredients,
                "available": True,
                "allow_dirty": False,
            })
            print(f"Added '{name}' to the menu.")

        elif choice == 0:
            break
        else:
            print("Invalid selection, please try again.")


def main():
    while True:
        print("\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("  CAMPUS COFFEE SHOP ORDERING SYSTEM")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("1. Customer - Place an Order")
        print("2. Barista - View Queue & Complete Orders")
        print("3. Manager - Inventory & Menu Management")
        print("0. Exit")

        choice = get_valid_int("Select your role: ")

        if choice == 1:
            customer_mode()
        elif choice == 2:
            barista_mode()
        elif choice == 3:
            manager_mode()
        elif choice == 0:
            print("Goodbye!")
            break
        else:
            print("Invalid selection, please try again.")


if __name__ == "__main__":
    main()