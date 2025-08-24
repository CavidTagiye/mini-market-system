import tkinter as tk
from tkinter import messagebox

# -------------------------
# Initial Data
# -------------------------
user = {"balance": 100}

products = {
    "🍎 Apple": {"price": 2, "stock": 10},
    "🍌 Banana": {"price": 3, "stock": 8},
    "🥛 Milk": {"price": 4, "stock": 5},
    "🥖 Bread": {"price": 1, "stock": 20},
    "🧃 Juice": {"price": 2, "stock": 7},
    "🍫 Chocolate": {"price": 5, "stock": 6},
    "🍇 Grapes": {"price": 3, "stock": 12},
    "🥩 Meat": {"price": 15, "stock": 4},
    "🧀 Cheese": {"price": 7, "stock": 5},
    "🍪 Cookies": {"price": 6, "stock": 10},
    "🍊 Orange": {"price": 3, "stock": 9},
    "🍍 Pineapple": {"price": 6, "stock": 3},
    "🥔 Potato": {"price": 1, "stock": 25},
    "🥕 Carrot": {"price": 1, "stock": 30},
    "🍉 Watermelon": {"price": 8, "stock": 2},
    "🥬 Lettuce": {"price": 2, "stock": 10},
    "🍓 Strawberry": {"price": 4, "stock": 15},
    "🍒 Cherry": {"price": 5, "stock": 8},
    "🥚 Eggs (dozen)": {"price": 3, "stock": 12},
    "🥤 Soda": {"price": 2, "stock": 14}
}


cart = {}

# -------------------------
# Functions
# -------------------------
def add_to_cart(product):
    if products[product]["stock"] <= 0:
        messagebox.showwarning("Warning", f"{product} is out of stock!")
        return
    if cart.get(product, 0) >= products[product]["stock"]:
        messagebox.showwarning("Warning", f"Cannot add more than available stock ({products[product]['stock']})")
        return

    cart[product] = cart.get(product, 0) + 1
    update_cart()

def remove_from_cart(product):
    if product in cart:
        cart[product] -= 1
        if cart[product] <= 0:
            del cart[product]
    update_cart()

def update_cart():
    for widget in cart_frame.winfo_children():
        widget.destroy()

    if not cart:
        tk.Label(cart_frame, text="Cart: Empty", font=("Arial", 12)).pack()
    else:
        for p, q in cart.items():
            row = tk.Frame(cart_frame)
            row.pack(fill="x", pady=2)

            tk.Label(row, text=f"{p} x{q}", font=("Arial", 12)).pack(side="left")

            # Remove button
            tk.Button(row, text="Remove", command=lambda prod=p: remove_from_cart(prod)).pack(side="right")

def checkout():
    if not cart:
        messagebox.showinfo("Info", "Cart is empty!")
        return

    total = sum(products[p]["price"] * q for p, q in cart.items())

    if total > user["balance"]:
        messagebox.showerror("Error", "Insufficient balance!")
        return

    # Update balance and stock
    user["balance"] -= total
    for p, q in cart.items():
        products[p]["stock"] -= q

    cart.clear()
    update_cart()
    balance_label.config(text=f"Balance: {user['balance']} $")
    display_products()
    messagebox.showinfo("Success", f"Purchase complete! You paid {total} $")

def display_products():
    for widget in products_frame.winfo_children():
        widget.destroy()

    row, col = 0, 0
    for name, info in products.items():
        # Product info
        text = f"{name}\nPrice: {info['price']} $\nStock: {info['stock']}"
        lbl = tk.Label(products_frame, text=text, font=("Arial", 12), relief="groove", padx=10, pady=5, width=18)
        lbl.grid(row=row, column=col, padx=10, pady=10)

        # Add button
        btn = tk.Button(products_frame, text="Add to Cart", command=lambda n=name: add_to_cart(n))
        btn.grid(row=row+1, column=col, padx=10, pady=5)

        col += 1
        if col > 4:  # 5 items per row
            col = 0
            row += 2


# -------------------------
# GUI
# -------------------------
window = tk.Tk()
window.title("Mini Market System")
window.geometry("750x550")

balance_label = tk.Label(window, text=f"Balance: {user['balance']} $", font=("Arial", 14, "bold"))
balance_label.pack(pady=5)

products_frame = tk.Frame(window)
products_frame.pack(pady=5)

display_products()

cart_title = tk.Label(window, text="Your Cart", font=("Arial", 14, "bold"))
cart_title.pack(pady=5)

cart_frame = tk.Frame(window)
cart_frame.pack(pady=5)
update_cart()

checkout_button = tk.Button(window, text="Checkout", font=("Arial", 14, "bold"), bg="green", fg="white", command=checkout)
checkout_button.pack(pady=10)

window.mainloop()
