import csv
import os

CSV_FILE = "medicines.csv"
FIELDNAMES = ["ID", "Name", "Quantity", "Price"]


def load_medicines(filename=CSV_FILE):
    """Load medicines from CSV into a list of dictionaries."""
    medicines = []
    if not os.path.exists(filename):
        with open(filename, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()
        return medicines

    with open(filename, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if not row or not row.get("ID"):
                continue
            medicines.append(
                {
                    "ID": row["ID"].strip(),
                    "Name": row["Name"].strip(),
                    "Quantity": int(row["Quantity"]),
                    "Price": float(row["Price"]),
                }
            )
    return medicines


def save_medicines(medicines, filename=CSV_FILE):
    """Write the list of medicine dictionaries back to the CSV file."""
    with open(filename, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for med in medicines:
            writer.writerow(
                {
                    "ID": med["ID"],
                    "Name": med["Name"],
                    "Quantity": med["Quantity"],
                    "Price": f"{med['Price']:.2f}",
                }
            )


def generate_next_id(medicines):
    """Generate next sequential ID starting from M1 (M1, M2, M3, ...)."""
    max_num = 0
    for med in medicines:
        med_id = med["ID"].upper()
        if med_id.startswith("M") and med_id[1:].isdigit():
            num = int(med_id[1:])
            if num > max_num:
                max_num = num
    return f"M{max_num + 1}"


def find_medicine(medicines, med_id):
    """Find a medicine dictionary by ID (case-insensitive)."""
    target = med_id.strip().upper()
    for med in medicines:
        if med["ID"].upper() == target:
            return med
    return None


def add_medicine(medicines):
    """Option 1: Add a new medicine."""
    name = input("Name: ").strip()
    if not name:
        print("Invalid name. Name cannot be empty.")
        return

    try:
        quantity = int(input("Quantity: ").strip())
        price = float(input("Price: ").strip())
    except ValueError:
        print("Invalid input. Quantity must be an integer and Price must be a number.")
        return

    if quantity < 0 or price < 0:
        print("Invalid input. Quantity and Price cannot be negative.")
        return

    new_id = generate_next_id(medicines)
    new_med = {
        "ID": new_id,
        "Name": name,
        "Quantity": quantity,
        "Price": price,
    }
    medicines.append(new_med)
    save_medicines(medicines)
    print(
        f"Medicine added. ID: {new_med['ID']} | {new_med['Name']} | "
        f"Qty: {new_med['Quantity']} | Price: {new_med['Price']:.2f}"
    )


def view_stock(medicines):
    """Option 2: View all medicines in stock."""
    if not medicines:
        print("No medicines in stock.")
        return

    print("\n--- Current Stock ---")
    print(f"{'ID':<8} {'Name':<20} {'Quantity':<10} {'Price':<10}")
    print("-" * 52)
    for med in medicines:
        print(
            f"{med['ID']:<8} {med['Name']:<20} {med['Quantity']:<10} {med['Price']:<10.2f}"
        )


def sell_medicine(medicines):
    """Option 3: Sell medicines, reduce stock, and generate bill."""
    med_id = input("ID: ").strip()
    med = find_medicine(medicines, med_id)
    if not med:
        print(f"Medicine with ID '{med_id}' not found.")
        return

    try:
        sell_qty = int(input("Quantity: ").strip())
    except ValueError:
        print("Invalid quantity. Please enter an integer.")
        return

    if sell_qty < 0:
        print("Invalid quantity. Quantity cannot be negative.")
        return

    if sell_qty > med["Quantity"]:
        print(f"Insufficient stock. Available: {med['Quantity']}")
        return

    med["Quantity"] -= sell_qty
    bill_amount = sell_qty * med["Price"]
    save_medicines(medicines)

    print(f"Sold {sell_qty} units. Bill: {bill_amount:.2f}")
    if med["Quantity"] == 0:
        print(f"Stock left: {med['Quantity']} | Out of stock!")
    else:
        print(f"Stock left: {med['Quantity']}")


def delete_medicine(medicines):
    """Option 4: Delete a medicine by ID."""
    med_id = input("ID: ").strip()
    med = find_medicine(medicines, med_id)
    if not med:
        print(f"Medicine with ID '{med_id}' not found.")
        return

    medicines.remove(med)
    save_medicines(medicines)
    print(f"Medicine {med['ID']} deleted.")


def low_stock_report(medicines):
    """Option 5: Display medicines with quantity strictly below 10."""
    low_items = [med for med in medicines if med["Quantity"] < 10]
    if not low_items:
        print("No low-stock medicines (all quantities are 10 or above).")
        return

    print("\n--- Low Stock Report (Quantity < 10) ---")
    for med in low_items:
        print(f"{med['ID']} | {med['Name']} | Qty: {med['Quantity']} (Low stock)")


def inventory_value(medicines):
    """Option 6: Calculate and display total inventory value."""
    total_value = sum(med["Quantity"] * med["Price"] for med in medicines)
    print(f"Total inventory value: {total_value:.2f}")


def main():
    medicines = load_medicines()

    while True:
        print("\n=== Pharmacy Inventory System ===")
        print("1. Add Medicine")
        print("2. View Stock")
        print("3. Sell Medicine")
        print("4. Delete Medicine")
        print("5. Low-Stock Report")
        print("6. Inventory Value")
        print("7. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_medicine(medicines)
        elif choice == "2":
            view_stock(medicines)
        elif choice == "3":
            sell_medicine(medicines)
        elif choice == "4":
            delete_medicine(medicines)
        elif choice == "5":
            low_stock_report(medicines)
        elif choice == "6":
            inventory_value(medicines)
        elif choice == "7":
            print("Exiting Pharmacy Inventory System. Goodbye!")
            break
        else:
            print("Invalid option. Please choose between 1 and 7.")


if __name__ == "__main__":
    main()
