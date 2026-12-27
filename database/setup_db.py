import sqlite3
from pathlib import Path


def main():
    DB_PATH = Path(__file__).parent / "practice.db"

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("PRAGMA foreign_keys = ON")

    # Drop existing tables
    cur.execute("DROP TABLE IF EXISTS orders")
    cur.execute("DROP TABLE IF EXISTS customers")

    # Create customers table
    cur.execute("""
    CREATE TABLE customers (
        customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        city TEXT
    )
    """)

    # Create orders table
    cur.execute("""
    CREATE TABLE orders (
        order_id INTEGER PRIMARY KEY AUTOINCREMENT,
        amount REAL NOT NULL,
        order_date TEXT NOT NULL,
        status TEXT,
        customer_id INTEGER NOT NULL,
        FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id)
    )
    """)

    # Customer values
    customers = [
        ("Rathi", "Trichy"),
        ("Harini", "Devakottai"),
        ("Raghu", "Chennai"),
        ("Devi", "Sivaganga"),
        ("Arun", "Coimbatore"),
        ("Abi", "Pudukkottai"),
        ("Raju", "Karaikudi"),
        ("Roopa", "Trichy")
    ]

    # Insert customers
    cur.executemany("""
    INSERT INTO customers (name, city)
    VALUES (?, ?)
    """, customers)

    # Order values
    orders = [
        (1000, "2026-01-01", "Pending", 1),
        (2000, "2026-01-02", "Delivered", 2),
        (3000, "2026-01-03", "Cancelled", 3),
        (4000, "2026-01-04", "Pending", 4),
        (5000, "2026-01-05", "Delivered", 5),
        (6000, "2026-01-06", "Delivered", 6),
        (7000, "2026-01-07", "Pending", 7),
        (8000, "2026-01-08", "Delivered", 8),
        (12000, "2026-01-05", "Cancelled", 4),
        (45000, "2026-01-05", "Delivered", 5),
        (2700, "2026-01-18", "Pending", 8),
        (7200, "2026-01-27", "Delivered", 3)
    ]

    # Insert orders
    cur.executemany("""
    INSERT INTO orders (amount, order_date, status, customer_id)
    VALUES (?, ?, ?, ?)
    """, orders)
    # Save changes
    conn.commit()
    cur.execute("select count(*)from customers")
    print("Total Customers:",cur.fetchone()[0])
    cur.execute("select count(*)from orders")
    print("Total Orders:",cur.fetchone()[0])
# Close connection
    conn.close()

if __name__ == "__main__":
    main()