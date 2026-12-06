import os
import ollama

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")
__all__ = ["chat_with_model", "calculate_total", "handle_payment", "modify_order_with_ai", "drive_thru_order_payment"]

### Function to handle the chat interaction ###
def chat_with_model(prompt, step=None):
    try:
        # Customize the prompt based on the step
        if step == 1:
            concise_prompt = f"{prompt} Act like you're an employee taking orders at the drive-thru and managing orders."
        elif step == 2:
            concise_prompt = (f"{prompt} Analyze the order and suggest applicable discounts, promotions,"
                              f" or recommendations based on the items in the order.")
        elif step == 3:
            concise_prompt = (f"{prompt} Confirm that the payment came through for the order and tell the customer "
                              f"to wait for the next window to collect the order. "
                              f"Also tell the customer the average waiting time of the customer order.")
        else:
            concise_prompt = prompt  # Default behavior

        stream = ollama.chat(
            model=OLLAMA_MODEL,
            messages=[{'role': 'user', 'content': concise_prompt}],
            stream=True,
        )
        response = "".join(chunk['message']['content'] for chunk in stream)
        return response[:1000] + "..." if len(response) > 1000 else response
    except Exception as e:
        print(f"Error in chat_with_model: {e}")
        return "AI service is currently unavailable."

#### Function to calculate the total cost of the order ####
def calculate_total(order, menu):
    total = 0
    for item in order:
        for category, items in menu.items():
            if isinstance(items, dict):
                if item in items:
                    if isinstance(items[item], dict):  # For meals
                        total += items[item]['price']
                    else:  # For individual items
                        total += items[item]
                else:  # Check nested categories like Juices
                    for sub_item, sub_details in items.items():
                        if isinstance(sub_details, dict) and item in sub_details:
                            total += sub_details[item]
                            break
    return total

#### Function to check if an item (including nested ones like Juices) is on the menu ####
def is_on_menu(item, menu):
    for items in menu.values():
        if isinstance(items, dict):
            if item in items:
                return True
            if any(isinstance(sub, dict) and 'price' not in sub and item in sub for sub in items.values()):
                return True
    return False

#### Function to let the user choose items from the menu ####
def choose_items_from_menu(menu):
    order = []
    print("Please choose items from the menu:")

    for category, items in menu.items():
        print(f"\n{category}:")
        if isinstance(items, dict):
            for item, details in items.items():
                if isinstance(details, dict):  # For nested categories or meals
                    if 'price' in details:  # For meals
                        print(f"  {item}: ${details['price']:.2f}")
                    else:  # For nested categories like Juices
                        for sub_item, sub_price in details.items():
                            print(f"  {sub_item}: ${sub_price:.2f}")
                else:  # For individual items
                    print(f"  {item}: ${details:.2f}")

    while True:
        item = input("\nEnter the item you want to add to your order (or type 'done' to finish): ").strip()
        if item.lower() == 'done':
            break
        found = False
        for category, items in menu.items():
            if isinstance(items, dict):
                if item in items:  # Check top-level items
                    order.append(item)
                    print(f"Added {item} to your order.")
                    found = True
                    break
                else:  # Check nested categories like Juices
                    for sub_item, sub_details in items.items():
                        if isinstance(sub_details, dict) and item in sub_details:
                            order.append(item)
                            print(f"Added {item} to your order.")
                            found = True
                            break
                    if found:
                        break
        if not found:
            print(f"{item} is not available in the menu. Please choose from the menu.")

    return order

# Function to modify the order based on user input and provide AI commentary
def modify_order_with_ai(order, menu):
    print("\nYour current order:", order)
    while True:
        modification_request = input(
            ####e.g., 'Add Sprite', 'Remove Pineapple Ice Cream', 'Change Chicken Burger meal to Cheeseburger meal'####
            "Do you want to add, remove, or change any item? (If not: 'no' , 'nothing'): "
        ).strip()

        if not modification_request:
            print("No changes made to the order.")
            break

        # Check for user response indicating no change
        if modification_request.lower() in ["no", "nothing"]: ## if user prompt no, nothing then order will not be changed.
            print("Nothing has changed.")
            break

        # Process the user's modification request
        if modification_request.lower().startswith("add "): ## user need to prompt 'add' before the item to add into order
            item_to_add = modification_request[4:].strip()
            if is_on_menu(item_to_add, menu):
                order.append(item_to_add)
                print(f"Added {item_to_add} to your order.")
            else:
                print(f"{item_to_add} is not available in the menu.")
        elif modification_request.lower().startswith("remove "): ## user need to prompt 'remove' before the item to remove from order
            item_to_remove = modification_request[7:].strip()
            if item_to_remove in order:
                order.remove(item_to_remove)
                print(f"Removed {item_to_remove} from your order.")
            else:
                print(f"{item_to_remove} is not in your order.")
        elif modification_request.lower().startswith("change "): ## user need to prompt 'change' before the item to make changes in the order
            #### Handle changes like "Change Chicken Burger meal to Cheeseburger meal" ####
            change_parts = modification_request[7:].split(" to ")
            if len(change_parts) == 2:
                item_to_remove, item_to_add = change_parts[0].strip(), change_parts[1].strip()
                if item_to_remove in order and is_on_menu(item_to_add, menu):
                    order.remove(item_to_remove)
                    order.append(item_to_add)
                    print(f"Changed {item_to_remove} to {item_to_add} in your order.")
                else:
                    print(f"Unable to change {item_to_remove} to {item_to_add}. Please check the menu.")
            else:
                print("Invalid change request. Use the format 'Change X to Y'.")
        else:
            print("Invalid request. Please use 'Add X', 'Remove X', or 'Change X to Y'.")

        # Ask the AI to comment on the changes
        ai_response = chat_with_model(
            f"The customer modified their order: {modification_request}. Current order: {order}. Comment on the changes.",
            step=1,
        )
        print("\nARTIFICIAL INTELLIGENCE COMMENTARY:", ai_response)

        # Ask if the user wants to make more modifications
        more_changes = input("Do you want to make more changes? (yes/no): ").strip().lower()
        if more_changes != "yes":
            break

    return order  # Return the updated order

# Function to suggest promotions or recommendations
def suggest_promotions(order, menu):
    print("\nAnalyzing your order for promotions and recommendations...")
    ai_response = chat_with_model(
        f"Here is the current order: {order}. Suggest applicable discounts, promotions, "
        f"or recommendations based on the items in the order.",
        step=2,
    )
    print("\nARTIFICIAL INTELLIGENCE SUGGESTIONS:", ai_response)

# Function to handle payment
def handle_payment(total_amount):
    while True:
        try:
            payment = round(float(input(f"Please enter the payment amount (Total: ${total_amount:.2f}): ")), 2)
            total_amount = round(total_amount, 2)
            if payment == total_amount:
                return "Payment successful. Thank you!"
            elif payment < total_amount:
                print(f"Payment failed. Please enter at least ${total_amount:.2f}.")
            else:
                change = payment - total_amount
                return f"Payment successful. Your change is ${change:.2f}. Thank you!"
        except ValueError:
            print("Invalid input. Please enter a valid number.")

# Main function to manage the drive-thru order payment
def drive_thru_order_payment(menu_data):
    print("Welcome to the Drive-Thru Order Payment Management System!")

    # Step 1: Let the user choose items from the menu
    initial_order = choose_items_from_menu(menu_data)

    # Step 2: Allow the user to modify the order and get AI commentary
    current_order = modify_order_with_ai(initial_order, menu_data)

    # Step 3: Suggest promotions or recommendations based on the order
    suggest_promotions(current_order, menu_data)

    # Step 4: Calculate the total cost of the modified order
    total_amount = calculate_total(current_order, menu_data)
    print(f"\nYour updated order total is: ${total_amount:.2f}")

    # Step 5: Handle the payment
    payment_result = handle_payment(total_amount)
    print(payment_result)

    # Step 6: Confirm the order and payment using AI
    confirmation_prompt = (
        f"Please confirm the following order and payment:\n"
        f"Order: {current_order}\n"
        f"Total Amount: ${total_amount:.2f}\n"
    )
    print("\nConfirmation Response: ", flush=True)
    confirmation_response = chat_with_model(confirmation_prompt, step=3)
    print(f"\nConfirmation: {confirmation_response}")

# Define the menu
menu = {
    "Drinks": {
        "Pepsi": 1.20,
        "Sprite": 1.20,
        "Water": 0.99,
        "Juices": {
            "Orange juice": 1.30,
            "Apple juice": 1.30
        }
    },
    "Burgers": {
        "Chicken Burger": 4.99,
        "Cheeseburger": 3.99,
        "Hamburger": 2.99
    },
    "Ice Cream": {
        "Pineapple Ice Cream": 2.99,
        "Chocolate Ice Cream": 2.99,
        "Strawberry Ice Cream": 2.99,
        "Vanilla Ice Cream": 2.99
    },
    "Meals": {
        "Chicken Burger meal": {
            "Items": ["Chicken Burger", "Drink", "French fries"],
            "price": 5.99
        },
        "Cheeseburger meal": {
            "Items": ["Cheeseburger", "Drink", "French fries"],
            "price": 6.49
        },
        "Hamburger meal": {
            "Items": ["Hamburger", "Drink", "French fries"],
            "price": 5.49
        }
    },
    "Child Meals": {
        "Chicken Burger Child meal": {
            "Items": ["Chicken Burger", "Drink", "French fries", "Toy"],
            "price": 3.99
        },
        "Cheeseburger Child meal": {
            "Items": ["Cheeseburger", "Drink", "French fries", "Toy"],
            "price": 3.99
        }
    }
}

# Run the drive-thru order payment management system
if __name__ == "__main__":
    drive_thru_order_payment(menu)