from operation import load_products, display_products, purchase_products, restock_products

PRODUCTS_FILE = "products.txt"

def main():
    """
    Main function to run the WeCare Inventory Management System.

    This function:
    - Loads product data from the specified text file.
    - Displays a menu allowing the user to:
        1. View all available products.
        2. Restock products (with validation and invoice generation).
        3. Sell products to customers (with input checks, VAT, and discount logic).
        4. Exit the system.
    - Updates the product data back into the file after each operation to persist changes.

    Parameters:
        None

    Returns:
        None
    """

    products = load_products(PRODUCTS_FILE)

    while True:
        print("\nWelcome to WeCare Inventory Management System")
        print("1. View Products")
        print("2. Restock Product")
        print("3. Sell Product")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            display_products(products)
        elif choice == '2':
            products = restock_products(products)
        elif choice == '3':
            products = purchase_products(products)
        elif choice == '4':
            print("Exiting program.")
            break
        else:
            print("Invalid choice.")

        with open(PRODUCTS_FILE, "w") as f:
            for product in products.values():
                line = f"{product['name']}, {product['brand']}, {product['quantity']}, {product['cost_price']}, {product['country']}"
                f.write(line + "\n")

if __name__ == "__main__":
    main()
