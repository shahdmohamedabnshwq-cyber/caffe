import tkinter as tk
from tkinter import messagebox, ttk

# -------------------------
#  Main Application Class
# -------------------------
class CafeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Cafe Ordering System")
        self.root.geometry("500x400")

        self.menu_items = {
            "Espresso": 50,
            "Cappuccino": 60,
            "Latte": 55,
            "Mocha": 65,
            "Tea": 20,
        }

        self.cart = []

        self.create_widgets()

    # -------------------------
    #  GUI Components
    # -------------------------
    def create_widgets(self):
        title = tk.Label(self.root, text="Welcome to the Cafe", font=("Arial", 18, "bold"))
        title.pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        # Menu list
        tk.Label(frame, text="Menu", font=("Arial", 14)).grid(row=0, column=0)
        self.menu_list = tk.Listbox(frame, height=8, width=20)
        self.menu_list.grid(row=1, column=0, padx=10)

        for item in self.menu_items:
            self.menu_list.insert(tk.END, f"{item} - {self.menu_items[item]} EGP")

        # Cart list
        tk.Label(frame, text="Cart", font=("Arial", 14)).grid(row=0, column=1)
        self.cart_list = tk.Listbox(frame, height=8, width=20)
        self.cart_list.grid(row=1, column=1, padx=10)

        # Buttons
        btn_add = tk.Button(self.root, text="Add to Cart", width=20, command=self.add_to_cart)
        btn_add.pack(pady=5)

        btn_checkout = tk.Button(self.root, text="Checkout", width=20, command=self.checkout)
        btn_checkout.pack(pady=5)

    # -------------------------
    #  Add to Cart Function
    # -------------------------
    def add_to_cart(self):
        selection = self.menu_list.curselection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select an item from the menu.")
            return

        item_text = self.menu_list.get(selection)
        item_name = item_text.split(" - ")[0]

        self.cart.append(item_name)
        self.cart_list.insert(tk.END, item_name)

        messagebox.showinfo("Added", f"{item_name} added to cart.")

    # -------------------------
    #  Checkout Function
    # -------------------------
    def checkout(self):
        if not self.cart:
            messagebox.showwarning("Empty Cart", "Your cart is empty!")
            return

        total = sum(self.menu_items[item] for item in self.cart)

        messagebox.showinfo("Order Complete", f"Your total is {total} EGP.\nThank you ❤️")

        # Clear cart after checkout
        self.cart.clear()
        self.cart_list.delete(0, tk.END)

# -------------------------
#  Run Application
# -------------------------
if __name__== "__main__":
    root = tk.Tk()
    app = CafeApp(root)
    root.mainloop()