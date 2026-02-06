import mysql.connector

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "praveen123",
    "database": "inventory_db"
}


def connect_db():
    return mysql.connector.connect(**DB_CONFIG)


def add_product():
    try:
        pid = int(input("Product ID: "))
        name = input("Product Name: ").strip()
        category = input("Category: ").strip()
        qty = int(input("Quantity: "))
        price = float(input("Price: "))

        if not name or not category or qty < 0 or price < 0:
            print("Invalid input.")
            return

        conn = connect_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO products VALUES (%s, %s, %s, %s, %s)",
            (pid, name, category, qty, price)
        )
        conn.commit()
        conn.close()
        print("Product added successfully.")

    except mysql.connector.IntegrityError:
        print("Product ID already exists.")
    except ValueError:
        print("Invalid data type.")


def view_products():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products")
    rows = cur.fetchall()
    conn.close()

    if not rows:
        print("No products found.")
        return

    print("\n--- Inventory ---")
    for r in rows:
        print(f"ID:{r[0]} | {r[1]} | {r[2]} | Qty:{r[3]} | ₹{r[4]}")


def update_product():
    try:
        pid = int(input("Enter Product ID to update: "))
        qty = int(input("New Quantity: "))
        price = float(input("New Price: "))

        conn = connect_db()
        cur = conn.cursor()
        cur.execute(
            "UPDATE products SET quantity=%s, price=%s WHERE product_id=%s",
            (qty, price, pid)
        )

        if cur.rowcount == 0:
            print("Product not found.")
        else:
            conn.commit()
            print("Product updated successfully.")

        conn.close()

    except ValueError:
        print("Invalid input.")


def delete_product():
    pid = input("Enter Product ID to delete: ")

    conn = connect_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM products WHERE product_id=%s", (pid,))

    if cur.rowcount == 0:
        print("Product not found.")
    else:
        conn.commit()
        print("Product deleted.")

    conn.close()


def low_stock_report():
    threshold = int(input("Enter stock threshold: "))

    conn = connect_db()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM products WHERE quantity <= %s", (threshold,)
    )
    rows = cur.fetchall()
    conn.close()

    print("\n--- Low Stock Report ---")
    for r in rows:
        print(f"{r[1]} | Qty:{r[3]}")


def product_count():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM products")
    count = cur.fetchone()[0]
    conn.close()
    print(f"Total Products: {count}")


def bulk_update():
    print("Bulk Update (Increase Quantity)")
    amount = int(input("Increase quantity by: "))

    conn = connect_db()
    cur = conn.cursor()
    cur.execute(
        "UPDATE products SET quantity = quantity + %s",
        (amount,)
    )
    conn.commit()
    conn.close()
    print("Bulk update completed.")


def main():
    while True:
        print("\n--- Inventory Management System ---")
        print("1. Add Product")
        print("2. View Products")
        print("3. Update Product")
        print("4. Delete Product")
        print("5. Low Stock Report")
        print("6. Product Count")
        print("7. Bulk Update Quantity")
        print("8. Exit")

        choice = input("Enter choice (1-8): ")

        if choice == "1":
            add_product()
        elif choice == "2":
            view_products()
        elif choice == "3":
            update_product()
        elif choice == "4":
            delete_product()
        elif choice == "5":
            low_stock_report()
        elif choice == "6":
            product_count()
        elif choice == "7":
            bulk_update()
        elif choice == "8":
            print("Exiting Inventory System.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
