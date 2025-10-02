from pyscript import document

prices = {  # The menu items and their prices.
    "strawberry": ("Strawberry Matcha Bento Cake", 120),
    "choco": ("Choco Lava Bento Cake", 100),
    "peanut": ("Peanut Butter Bento Cake", 100),
    "cookies": ("Cookies and Cream Bento Cake", 110),
    "caramel": ("Caramel Bento Cake", 100)
}

def create_order(e):  # This gets the information inputted in the checkbox and input box.
    # Get customer details
    name = document.getElementById("name").value
    address = document.getElementById("address").value
    contact = document.getElementById("contact").value

    # Collects the selected items.
    items = [item_name for item_id, (item_name, price) in prices.items()
             if document.getElementById(item_id).checked]

    # This computes the total price
    total = sum(price for item_id, (item_name, price) in prices.items()
                if document.getElementById(item_id).checked)

    # This creates the order summary.
    order_summary = (
        f"""Order for: {name}
Address: {address}
Contact: {contact}

Items Ordered: {", ".join(items)}
Total: ₱ {total:.2f}"""
        if items else "⚠️ No items selected. Please choose from the menu."
    )

    # Displays the results (order summary).
    document.getElementById("summary").textContent = order_summary


