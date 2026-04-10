from tkinter import *

screen_1 = Tk()
screen_1.title("Blitz Pizza App")
screen_1.geometry("600x700") # Increased height to fit all options
screen_1.config(background="orange2")

# --- Header Section ---
frame_1 = Frame(screen_1, bg="yellow")
frame_1.pack(fill="x")
title = Label(frame_1, text="Blitzer's Pizza", bg="yellow", fg="black", font=("Brush Script MT", 50, "bold"))
title.pack(anchor="center")

pizza_options = [("Margherita", 25), ("Very Veggie", 32), ("Ranch", 28), ("BBQ Chicken", 34), ("Pepperoni", 34), ("Pineapple Pizza", 31)]
size_options = [("Small - 8\"", 0), ("Medium - 10\"", 10), ("Large - 12\"", 30), ("Extra Large - 14\"", 40), ("Party Size", 60)]
crust_options = [("Thin", 0), ("Classic", 0), ("Thick", 7.5), ("Stuffed", 12.5), ("Gluten-Free", 5.0)]
extra_toppings = ["Extra Cheese", "Olives", "Jalapenos", "Sun-Dried Tomatoes", "Fresh Basil", "Mushrooms", "Onions"]

selected_pizza = StringVar(value="Margherita")
selected_size = StringVar(value="Small - 8\"")
selected_crust = StringVar(value="Classic")
topping_vars = {topping: BooleanVar() for topping in extra_toppings}

def create_section(parent, text, options, variable, is_radio=True):
    label = Label(parent, text=text, font=("Arial", 14, "bold"), bg="orange2")
    label.pack(anchor="w", padx=20, pady=(10, 0))
    
    frame = Frame(parent, bg="orange2")
    frame.pack(anchor="w", padx=40)

    if is_radio:
        for i, (name, price) in enumerate(options):
            rb = Radiobutton(
                frame,
                text=f"{name} (+${price})" if price > 0 else name,
                variable=variable,
                value=name,
                bg="orange2",
                activebackground="orange2"
            )
            # Arrange in 2 columns
            row = i // 2
            col = i % 2
            rb.grid(row=row, column=col, sticky="w", padx=10, pady=2)
    else:
        for i, topping in enumerate(extra_toppings):
            cb = Checkbutton(
                frame,
                text=topping,
                variable=topping_vars[topping],
                bg="orange2",
                activebackground="orange2"
            )
            # Arrange in 2 columns
            row = i // 2
            col = i % 2
            cb.grid(row=row, column=col, sticky="w", padx=10, pady=2)

create_section(screen_1, "1. Choose Your Pizza:", pizza_options, selected_pizza)
create_section(screen_1, "2. Select Size:", size_options, selected_size)
create_section(screen_1, "3. Choose Crust:", crust_options, selected_crust)
create_section(screen_1, "4. Add Extra Toppings ($2 each):", None, None, is_radio=False)

def place_order():
    print(f"Order Placed: {selected_size.get()} {selected_crust.get()} {selected_pizza.get()}")

order_btn = Button(screen_1, text="Place Order", font=("Arial", 12, "bold"), 
                   bg="green", fg="white", command=place_order)
order_btn.pack(pady=20)

screen_1.mainloop()
