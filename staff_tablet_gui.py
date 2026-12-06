import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import customtkinter as ctk

# Define the menu items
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
            "items": ["Chicken Burger", "Drink", "French fries"],
            "price": 5.99
        },
        "Cheeseburger meal": {
            "items": ["Cheeseburger", "Drink", "French fries"],
            "price": 6.49
        },
        "Hamburger meal": {
            "items": ["Hamburger", "Drink", "French fries"],
            "price": 5.49
        }
    },
    "Child Meals": {
        "Chicken Burger Child meal": {
            "items": ["Chicken Burger", "Drink", "French fries", "Toy"],
            "price": 3.99
        },
        "Cheeseburger Child meal": {
            "items": ["Cheeseburger", "Drink", "French fries", "Toy"],
            "price": 4.49
        }
    }
}
basket= {}
# Initialize total price variable
total_price = 0.0

# Main application window
window = tk.Tk()
window.title("Restaurant Tablet Order System")
window.geometry("1000x900")
window.resizable(False, False)
window.configure(bg='lightblue')

# Header label
label = tk.Label(window, text="Order System",
                 font=('Times', 30, 'bold italic'),
                 relief=tk.SUNKEN,
                 bd=20,
                 width=30,
                 height=1,
                 bg='lightblue')
label.pack()

# Frame to hold the menu display
menu_frame = tk.Frame(window, bg='black', relief=tk.RIDGE, bd=10, width=500, height=500)
menu_frame.place(relx=0.5, rely=0.5, anchor='center')
menu_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# Treeview styling
style = ttk.Style()
style.configure("Custom.Treeview.Heading",
                font=("Times", 16, "bold italic"),
                bg= "blue")

style.configure(
    "Custom.Treeview",
    font=("Times", 14, "bold italic"),
    rowheight=30,
    background="lightblue",  # Background color for rows
    fieldbackground="lightblue",  # Field background color
    foreground="black"
)

# Treeview widget to display menu
menu_tree = ttk.Treeview(menu_frame, columns=("Item", "Price"), show="headings", style="Custom.Treeview")
menu_tree.heading("Item", text="Item")
menu_tree.heading("Price", text="Price (£)")
menu_tree.column("Item", width=400)
menu_tree.column("Price", width=100)



# Frame for meal size selection
size_frame = tk.Frame(window, bg='lightblue', bd=2, width=5, height=50, relief=tk.RIDGE)
size_frame.place(relx=0.5, rely=0.5, anchor='center')
size_frame.pack(pady=10, side=tk.TOP, fill=tk.X)

meal_size = tk.StringVar(value="Medium")

# Label to show the current selection
size_label = tk.Label(size_frame, text="Select Meal Size:", font=("Times", 20, "bold italic"), bg="lightblue")
size_label.pack(side=tk.LEFT, padx=10)



# Medium Meal Switch
medium_option = ctk.CTkSwitch(
    size_frame,
    text="Medium Meal",
    variable=meal_size,
    onvalue="Medium",
    offvalue="",
    height= 10 ,
    width = 50,
    text_color="black",
    fg_color="red",
    button_hover_color="black",
    progress_color= 'green',
    button_color= 'grey',
    bg_color="lightblue",
    border_color="black",
)
medium_option.pack(side=tk.LEFT, padx=10)

# Big Meal Switch
big_option = ctk.CTkSwitch(
    size_frame,
    text="Big Meal (+ £2)",
    variable=meal_size,
    onvalue="Big",
    offvalue="",
    height=10,
    width=50,
    text_color="black",
    fg_color="red",
    button_hover_color="black",
    progress_color='green',
    button_color='grey',
    bg_color="lightblue",
    border_color="black",
)
big_option.pack(side=tk.LEFT, padx=10)


# Enabled behaviour to make sure only one switch is active.
def toggle_switch(selected):
    if selected == "Medium":
        big_option.deselect()
        meal_size.set("Medium")
    elif selected == "Big":
        medium_option.deselect()
        meal_size.set("Big")


medium_option.configure(command=lambda: toggle_switch("Medium"))
big_option.configure(command=lambda: toggle_switch("Big"))

# Advanced Basket Section for selected items and their total
basket_frame = tk.Frame(window, bg='lightblue')
basket_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# Sub-frame for basket display and scrollbar
basket_display_frame = tk.Frame(basket_frame, bg='lightblue')
basket_display_frame.pack(fill=tk.BOTH, expand=True, side=tk.LEFT, padx=10, pady=10)

# Scrollbar for the basket Treeview
basket_scrollbar = ttk.Scrollbar(basket_display_frame, orient="vertical")
basket_tree = ttk.Treeview(
    basket_display_frame,
    columns=("Item", "Price"),
    show="headings",
    yscrollcommand=basket_scrollbar.set,
    style="Custom.Treeview"
)

# Configuration of the scrollbar
basket_scrollbar.config(command=basket_tree.yview)
basket_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Stylisation for the Basket Treeview
basket_tree.heading("Item", text="Chosen Item")
basket_tree.heading("Price", text="Price (£)")
basket_tree.column("Item", width=400, anchor="w")
basket_tree.column("Price", width=100, anchor="center")
basket_tree.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)

# Frame for total and control buttons
control_frame = tk.Frame(basket_frame, bg='lightgray', relief=tk.RAISED, bd=2, height=200)
control_frame.pack(fill=tk.X, expand=False, side=tk.RIGHT, padx=20, pady=100, anchor="n")




# Label of total price in pounds. Changes colours depend on the total price amount.
def update_total_label():
    if total_price < 15:
        total_label.config(text=f"Total: £{total_price:.2f}", fg="green")
    elif 15 <= total_price < 30:
        total_label.config(text=f"Total: £{total_price:.2f}", fg="orange")
    else:
        total_label.config(text=f"Total: £{total_price:.2f}", fg="red")


#Total Label with dynamic color behaviour
total_label = tk.Label(
    control_frame,
    text=f"Total: £0.00",
    font=("Arial", 16, "bold"),
    bg="lightgray",
    fg="green"  # Default text color
)
total_label.pack(pady=5)

# Function to handle meal size adjustments
def get_meal_price(base_price, is_meal):
    if is_meal and meal_size.get() == "Big":
        return base_price + 2.0  # Add $2 for Big Meal
    return base_price


# Function to check if an item belongs to the "Meals" category
def is_meal_item(item_name):
    return item_name in menu.get("Meals", {})


# Function to update the basket when an item is selected
def add_to_basket(event):
    global total_price

    # Get selected item
    selected_item = menu_tree.focus()
    if not selected_item:
        return

    item_values = menu_tree.item(selected_item, "values")  #Gets (Item and Price) values from Treeview
    if len(item_values) != 2 or not item_values[1]:  #Skips categories or invalid entries
        return

    item_name, price_string = item_values
    try:
        base_price = float(price_string)  # Convert price to float
    except ValueError:
        return

    # Check if the selected item is a meal
    is_meal = is_meal_item(menu_tree.item(selected_item, "text"))

    # Adjust price based on meal size only if the item is a meal
    adjusted_price = get_meal_price(base_price, is_meal)

    # Add to the basket Treeview
    basket_tree.insert("", "end", values=(item_name, f"{adjusted_price:.2f}"))

    # Update total price
    total_price += adjusted_price
    update_total_label()

# Bind double-click to add items to the basket
menu_tree.bind("<Double-1>", add_to_basket)

# Function to remove selected item from the basket
def remove_selected():
    global total_price
    selected_item = basket_tree.focus()  # Selected item in the basket
    if not selected_item:
        return
    item_values = basket_tree.item(selected_item, "values")  #(Item, Price) pair
    if len(item_values) == 2:
        try:
            price = float(item_values[1])  # Convert price to float
            total_price -= price  # Deduct price from total
            total_label.config(text=f"Total: ${total_price:.2f}")  # Update total price
        except ValueError:
            pass
    basket_tree.delete(selected_item)  # Remove the item from the basket


# Function to finalize the order
def finalize_order():
    global total_price
    basket_items = basket_tree.get_children()  # Get all items in the basket
    if not basket_items:
        messagebox.showinfo("Total Order", "Your basket is empty, try again.")  # Show message if basket is empty
        return

    # Generate order summary
    order_summary = ""
    for item in basket_items:
        item_values = basket_tree.item(item, "values")  # Get item name and price
        if len(item_values) == 2:
            order_summary += f"{item_values[0]} - ${item_values[1]}\n"

    # Add total price to the summary
    order_summary += f"\nTotal: ${total_price:.2f}"

    # Show order confirmation message
    messagebox.showinfo("Total Order", f"Your order has been placed:\n\n{order_summary}")

    # Clear the basket and reset the total price
    for item in basket_items:
        basket_tree.delete(item)  # Remove all items from the basket
    total_price = 0.0
    total_label.config(text=f"Total: ${total_price:.2f}")  # Reset total price


# Add buttons for removing items and finalizing order
button_frame = tk.Frame(window, bg='lightblue')  # Frame for the buttons
button_frame.pack(pady=10)

# Button to remove selected items
remove_button = ctk.CTkButton(master=control_frame, text="Remove Item", command=remove_selected,
                            font=("Arial", 16), fg_color= 'red', corner_radius=15)
remove_button.pack(pady=5)  # Add some space around the button

# Button to finalize the order
finalize_button = ctk.CTkButton(master=control_frame, text="Finalize Order", command=finalize_order,
                            font=("Arial", 16), fg_color= 'green', corner_radius=15)
finalize_button.pack(pady=5)  # Add some space around the button

# Function to add menu items
def add_menu_items(parent, items):
    for key, value in items.items():
        if isinstance(value, dict):  # Checks for meal dictionaries or subcategories
            if "price" in value and "items" in value:
                # Adding meals with price and description
                items_description = ", ".join(value["items"])
                price = value["price"]
                menu_tree.insert(parent, "end", text=key, values=(items_description, f"{price:.2f}"))
            else:
                # Adding subcategories or nested groups
                sub_id = menu_tree.insert(parent, "end", text=key, values=(key, ""), tags=("category",))
                add_menu_items(sub_id, value)
        elif isinstance(value, (int, float)):  # Handles plain numeric prices
            menu_tree.insert(parent, "end", text=key, values=(key, f"{value:.2f}"))
        else:  # Handles other types
            menu_tree.insert(parent, "end", text=key, values=(key, "-"))


# Populate the tree with the menu
for category, items in menu.items():
    parent_id = menu_tree.insert("", "end", text=category, values=(category, ""), tags=("category",))
    add_menu_items(parent_id, items)

# Apply tag styles
menu_tree.tag_configure("category", font=("Arial", 14, "bold"), foreground="black", background="lightgray")

menu_tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

# Run the application
window.mainloop()
