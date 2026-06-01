def read_products(filename):
    products = {}
    with open(filename, "r") as file:
        for line in file:
            parts = line.strip().split(", ")
            if len(parts) == 5:
                name, brand, qty, cost, country = parts
                products[name.lower()] = {
                    "name": name,
                    "brand": brand,
                    "quantity": int(qty),
                    "cost_price": float(cost),
                    "country": country
                }
    return products
