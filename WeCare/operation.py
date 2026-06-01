from read import read_products
from write import generate_invoice

def load_products(filename):
    return read_products(filename)


def display_products(products):
    print("\nAvailable Products:")
    for product in products.values():
        selling_price = product['cost_price'] * 2
        print(f"{product['name']} - {product['brand']} - Qty: {product['quantity']} - Price: Rs. {selling_price} - Country: {product['country']}")

def restock_products(products):
    vendor = input("Enter vendor/supplier name: ").strip()
    if not vendor:
        print("Vendor name cannot be empty.")
        return products

    items = []
    while True:
        name = input("Enter product name to restock: ").strip().lower()
        if not name:
            print("Product name cannot be empty.")
            continue

        try:
            qty = int(input("Enter quantity to add: "))
            if qty <= 0:
                print("Quantity must be greater than 0.")
                continue
            new_cost = float(input("Enter new cost price: "))
            if new_cost <= 0:
                print("Cost price must be greater than 0.")
                continue
        except ValueError:
            print("Invalid input.")
            continue

        if name in products:
            products[name]['quantity'] += qty
            products[name]['cost_price'] = new_cost
        else:
            brand = input("Enter brand name: ").strip()
            country = input("Enter country of origin: ").strip()
            products[name] = {
                "name": name,
                "brand": brand,
                "quantity": qty,
                "cost_price": new_cost,
                "country": country
            }

        items.append({
            "name": products[name]['name'],
            "brand": products[name]['brand'],
            "final_qty": qty,
            "cost_price": new_cost,
            "billed_qty": qty
        })

        more = input("Add another product? (y/n): ").lower()
        if more != 'y':
            break

    generate_invoice("restock", items, vendor, is_sale=False)
    return products

def purchase_products(products):
    customer = input("Enter customer name: ").strip()
    if not customer:
        print("Customer name cannot be empty.")
        return products

    items = []

    while True:
        name = input("Enter product name to buy: ").strip().lower()
        if name not in products:
            print("❌ Product not found.")
            continue

        available = products[name]['quantity']
        print(f"Available: {available}")

        try:
            qty = int(input("Enter quantity to buy: "))
            if qty <= 0:
                print("Quantity must be greater than 0.")
                continue
        except ValueError:
            print("Invalid quantity.")
            continue

        free = qty // 3
        total_deduction = qty + free

        if total_deduction > available:
            print(f"Not enough stock. You need {total_deduction} (including {free} free).")
            continue

        products[name]['quantity'] -= total_deduction

        items.append({
            "name": products[name]['name'],
            "brand": products[name]['brand'],
            "final_qty": total_deduction,
            "cost_price": products[name]['cost_price'] * 2,
            "billed_qty": qty
        })

        more = input("Buy another product? (y/n): ").lower()
        if more != 'y':
            break

    if items:
        generate_invoice("sale", items, customer, is_sale=True)
    else:
        print("No items purchased.")

    return products
