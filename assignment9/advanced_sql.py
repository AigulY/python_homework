import sqlite3

def main():
    # Task 1: Complex JOINs with Aggregation. Find the total price of each of the first 5 orders.
    try:
        conn = sqlite3.connect("../db/lesson.db")
        cursor = conn.cursor()
        conn.execute("PRAGMA foreign_keys = 1;")

        query = """
        SELECT o.order_id,
               SUM(p.price * li.quantity) AS total_price
        FROM orders o
        JOIN line_items li ON o.order_id = li.order_id
        JOIN products p ON li.product_id = p.product_id
        GROUP BY o.order_id
        ORDER BY o.order_id
        LIMIT 5;
        """

        try:
            cursor.execute(query)
            results = cursor.fetchall()

            print("Task 1. First 5 orders with total price:")
            for row in results:
                print(row)

        except sqlite3.Error as e:
            print("SQL error while running Task 1 query:", e)

        # Task 2: Understanding Subqueries. For each customer, find the average price of their orders.
        query2 = """
        SELECT c.customer_name,
               AVG(order_totals.total_price) AS average_total_price
        FROM customers c
        LEFT JOIN (
            SELECT o.customer_id AS customer_id_b,
                   SUM(p.price * li.quantity) AS total_price
            FROM orders o
            JOIN line_items li ON o.order_id = li.order_id
            JOIN products p ON li.product_id = p.product_id
            GROUP BY o.order_id
        ) AS order_totals
        ON c.customer_id = order_totals.customer_id_b
        GROUP BY c.customer_id
        ORDER BY c.customer_id;
        """

        try:
            cursor.execute(query2)
            results2 = cursor.fetchall()

            print("\nTask 2. Average order price per customer:")
            for row in results2:
                print(row)

        except sqlite3.Error as e:
            print("SQL error while running Task 2 query:", e)

        # Task 3: An Insert Transaction Based on Data.
        try:
            # Getting the customer_id for Perez and Sons
            cursor.execute(
                "SELECT customer_id FROM customers WHERE customer_name = ?;",
                ("Perez and Sons",)
            )
            customer_row = cursor.fetchone()
            if customer_row is None:
                print("Task 3 error: customer not found.")
                return
            customer_id = customer_row[0]

            # Getting the employee_id for Miranda Harris
            cursor.execute(
                "SELECT employee_id FROM employees WHERE first_name = ? AND last_name = ?;",
                ("Miranda", "Harris")
            )
            employee_row = cursor.fetchone()
            if employee_row is None:
                print("Task 3 error: employee not found.")
                return
            employee_id = employee_row[0]

            # Getting 5 least expensive product_ids
            cursor.execute("""
                SELECT product_id
                FROM products
                ORDER BY price ASC
                LIMIT 5;
            """)
            product_ids = [r[0] for r in cursor.fetchall()]

            conn.execute("BEGIN;")

            cursor.execute("""
                INSERT INTO orders (customer_id, employee_id)
                VALUES (?, ?)
                RETURNING order_id;
            """, (customer_id, employee_id))
            order_id = cursor.fetchone()[0]

            # Inserting 5 line_items (10 each)
            for pid in product_ids:
                cursor.execute("""
                    INSERT INTO line_items (order_id, product_id, quantity)
                    VALUES (?, ?, ?);
                """, (order_id, pid, 10))

            # Committing transaction
            conn.commit()
            print(f"\nTask 3. Created order_id: {order_id}")

            # Verifying: list line_item_ids, quantity, product_name for this order
            cursor.execute("""
                SELECT li.line_item_id, li.quantity, p.product_name
                FROM line_items li
                JOIN products p ON li.product_id = p.product_id
                WHERE li.order_id = ?
                ORDER BY li.line_item_id;
            """, (order_id,))
            rows = cursor.fetchall()

            print("Task 3. Line items for the new order:")
            for row in rows:
                print(row)

        except sqlite3.Error as e:
            conn.rollback()
            print("SQL error while running Task 3 query: ", e)

        # Task 4: Aggregation with HAVING. Find all employees associated with more than 5 orders.
        query4 = """
        SELECT e.employee_id,
               e.first_name,
               e.last_name,
               COUNT(o.order_id) AS order_count
        FROM employees e
        JOIN orders o ON e.employee_id = o.employee_id
        GROUP BY e.employee_id
        HAVING COUNT(o.order_id) > 5
        ORDER BY order_count DESC;
        """

        try:
            cursor.execute(query4)
            results4 = cursor.fetchall()

            print("\nTask 4. Employees with more than 5 orders:")
            for row in results4:
                print(row)

        except sqlite3.Error as e:
            print("SQL error while running Task 4 query:", e)

        conn.close()

    except sqlite3.Error as e:
        print("Database connection error: ", e)

if __name__ == "__main__":
    main()