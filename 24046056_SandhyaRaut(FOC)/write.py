from datetime import datetime

def generate_invoice(invoice_type, items, name, is_sale=True):
    now = datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"{invoice_type}invoice_{now}.txt"
    subtotal = 0

    with open(filename, "w") as f:
        f.write(f"{invoice_type.capitalize()} Invoice\n")
        f.write(f"Name: {name}\n")
        f.write(f"Date: {datetime.now()}\n\n")

        for item in items:
            line = f"{item['name']} ({item['brand']}), Quantity: {item['final_qty']}, Price per item: Rs. {item['cost_price']:.2f}"
            f.write(line + "\n")
            subtotal += item['cost_price'] * item['billed_qty']

        vat = subtotal * 0.13
        total = subtotal + vat

        f.write(f"\nTotal Amount (excluding VAT): Rs. {subtotal:.2f}")
        f.write(f"\nIncluding VAT (13%): Rs. {total:.2f}")

    print(f"{invoice_type.capitalize()} invoice saved as {filename}")
