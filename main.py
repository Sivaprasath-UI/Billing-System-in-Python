import json
from datetime import datetime

PRODUCT_FILE = "products.json"
BILL_FILE = "bills.json"
TAX_RATE = 0.05

def load_products():
    try:
        with open(PRODUCT_FILE, "r") as file:
            return json.load(file)
    except:
        return []

def save_products(products):
    with open(PRODUCT_FILE, "w") as file:
        json.dump(products, file, indent=4)

def load_bills():
    try:
        with open(BILL_FILE, "r") as file:
            return json.load(file)
    except:
        return []

def save_bills(bills):
    with open(BILL_FILE, "w") as file:
        json.dump(bills, file, indent=4)

def add_product(products):
    name = input("Enter product name: ")
    category = input("Enter category: ")
    try:
        price = float(input("Enter price: "))
    except:
        print("Invalid price")
        return

    product = {
        "id": len(products) + 1,
        "name": name,
        "category": category,
        "price": price
    }

    products.append(product)
    save_products(products)
    print("Product added")

def view_products(products):
    if not products:
        print("No products found")
        return

    for p in products:
        print(f"{p['id']} | {p['name']} | {p['category']} | ₹{p['price']}")

def add_to_cart(products, cart):
    view_products(products)
    try:
        pid = int(input("Enter product id: "))
        qty = int(input("Enter quantity: "))
    except:
        print("Invalid input")
        return

    for p in products:
        if p["id"] == pid:
            cart.append({
                "id": p["id"],
                "name": p["name"],
                "price": p["price"],
                "quantity": qty
            })
            print("Added to cart")
            return

    print("Product not found")

def view_cart(cart):
    if not cart:
        print("Cart empty")
        return

    total = 0
    for item in cart:
        t = item["price"] * item["quantity"]
        total += t
        print(f"{item['name']} x {item['quantity']} = ₹{t}")
    print("Total:", total)

def generate_bill(cart):
    if not cart:
        print("Cart empty")
        return

    subtotal = sum(i["price"] * i["quantity"] for i in cart)
    tax = subtotal * TAX_RATE
    total = subtotal + tax

    print("Subtotal:", subtotal)
    print("Tax:", tax)
    print("Total:", total)

    bill = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "items": cart,
        "subtotal": subtotal,
        "tax": tax,
        "total": total
    }

    bills = load_bills()
    bills.append(bill)
    save_bills(bills)

def main():
    products = load_products()
    cart = []

    while True:
        print("\n1.Add Product 2.View Products 3.Add to Cart 4.View Cart 5.Generate Bill 6.Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_product(products)
        elif choice == "2":
            view_products(products)
        elif choice == "3":
            add_to_cart(products, cart)
        elif choice == "4":
            view_cart(cart)
        elif choice == "5":
            generate_bill(cart)
        elif choice == "6":
            break
        else:
            print("Invalid")

if __name__ == "__main__":
    main()
