import sqlite3

def add_publisher(cursor, name):
    """Add a publisher (publisher name is UNIQUE)."""
    try:
        cursor.execute(
            "INSERT INTO publishers (name) VALUES (?);",
            (name,)
        )
        print(f"Added publisher: {name}")
    except sqlite3.IntegrityError:
        print(f"Publisher already exists: {name}")


def add_magazine(cursor, name, publisher_id):
    """Add a magazine (magazine name is UNIQUE)."""
    try:
        cursor.execute(
            "INSERT INTO magazines (name, publisher_id) VALUES (?, ?);",
            (name, publisher_id)
        )
        print(f"Added magazine: {name}")
    except sqlite3.IntegrityError:
        print(f"Magazine already exists (or invalid publisher_id): {name}")


def add_subscriber(cursor, name, address):
    """
    Add a subscriber.
    Name is NOT unique, address is NOT unique, but (name + address) should not duplicate.
    """
    try:
        cursor.execute(
            "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?;",
            (name, address)
        )
        result = cursor.fetchone()

        if result is not None:
            print(f"Subscriber already exists (same name & address): {name} / {address}")
            return result[0]  # return existing subscriber_id

        cursor.execute(
            "INSERT INTO subscribers (name, address) VALUES (?, ?);",
            (name, address)
        )
        print(f"Added subscriber: {name} / {address}")
        return cursor.lastrowid  # return new subscriber_id

    except sqlite3.Error as e:
        print("SQL error adding subscriber:", e)
        return None

def add_subscription(cursor, subscriber_id, magazine_id, expiration_date):
    """
    Add a subscription (join table).
    Prevent duplicates: same subscriber_id + magazine_id
    """
    try:
        cursor.execute(
            "SELECT subscription_id FROM subscriptions WHERE subscriber_id = ? AND magazine_id = ?;",
            (subscriber_id, magazine_id)
        )
        result = cursor.fetchone()
        if result is not None:
            print(f"Subscription already exists: subscriber {subscriber_id} -> magazine {magazine_id}")
            return

        cursor.execute(
            "INSERT INTO subscriptions (subscriber_id, magazine_id, expiration_date) VALUES (?, ?, ?);",
            (subscriber_id, magazine_id, expiration_date)
        )
        print(f"Added subscription: subscriber {subscriber_id} -> magazine {magazine_id} (expires {expiration_date})")

    except sqlite3.IntegrityError:
        print("Subscription already exists or foreign key invalid.")
    except sqlite3.Error as e:
        print("SQL error adding subscription:", e)


def main():
    db_path = "../db/magazines.db"

    try:
        # Connect to the database
        conn = sqlite3.connect(db_path)
        print(f"Connected successfully to: {db_path}")

        try:
            conn.execute("PRAGMA foreign_keys = 1;")
        except sqlite3.Error as e:
            print("SQL error enabling foreign keys:", e)

        cursor = conn.cursor()

        # Create a New SQLite Database
        try:
            conn.execute("SELECT 1;")
            print("Test SQL statement executed successfully.")
        except sqlite3.Error as e:
            print("SQL error while running test statement:", e)

        # Define Database Structure
        try:
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS publishers (
                publisher_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL UNIQUE
            );
            """)
        except sqlite3.Error as e:
            print("SQL error creating publishers table:", e)

        try:
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS magazines (
                magazine_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL UNIQUE,
                publisher_id INTEGER NOT NULL,
                FOREIGN KEY (publisher_id) REFERENCES publishers(publisher_id)
            );
            """)
        except sqlite3.Error as e:
            print("SQL error creating magazines table:", e)

        try:
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS subscribers (
                subscriber_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                address TEXT NOT NULL
            );
            """)
        except sqlite3.Error as e:
            print("SQL error creating subscribers table:", e)

        try:
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS subscriptions (
                subscription_id INTEGER PRIMARY KEY,
                subscriber_id INTEGER NOT NULL,
                magazine_id INTEGER NOT NULL,
                expiration_date TEXT NOT NULL,
                FOREIGN KEY (subscriber_id) REFERENCES subscribers(subscriber_id),
                FOREIGN KEY (magazine_id) REFERENCES magazines(magazine_id),
                UNIQUE (subscriber_id, magazine_id)
            );
            """)
        except sqlite3.Error as e:
            print("SQL error creating subscriptions table:", e)

        # Populate Tables with Data

        # Publishers
        add_publisher(cursor, "Manhattan Book Group")
        add_publisher(cursor, "Dreamy Details Books")
        add_publisher(cursor, "Nature Press")

        cursor.execute("SELECT publisher_id FROM publishers WHERE name = ?;", ("Manhattan Book Group",))
        tech_pub_id = cursor.fetchone()[0]

        cursor.execute("SELECT publisher_id FROM publishers WHERE name = ?;", ("Dreamy Details Books",))
        health_pub_id = cursor.fetchone()[0]

        cursor.execute("SELECT publisher_id FROM publishers WHERE name = ?;", ("Nature Press",))
        nature_pub_id = cursor.fetchone()[0]

        # Magazines
        add_magazine(cursor, "Easy Python", tech_pub_id)
        add_magazine(cursor, "Wellness Today", health_pub_id)
        add_magazine(cursor, "Wildlife World", nature_pub_id)

        # Subscribers
        sub1_id = add_subscriber(cursor, "Alex James", "100 Main St, Cincinnati, OH")
        sub2_id = add_subscriber(cursor, "Anna Maria", "55 Oak Ave, Miami, FL")
        sub3_id = add_subscriber(cursor, "Alex James", "200 Pine Rd, Austin, TX")

        # Get magazine_ids by name
        cursor.execute("SELECT magazine_id FROM magazines WHERE name = ?;", ("Easy Python",))
        mag_python_id = cursor.fetchone()[0]

        cursor.execute("SELECT magazine_id FROM magazines WHERE name = ?;", ("Wellness Today",))
        mag_wellness_id = cursor.fetchone()[0]

        cursor.execute("SELECT magazine_id FROM magazines WHERE name = ?;", ("Wildlife World",))
        mag_wildlife_id = cursor.fetchone()[0]

        # Subscriptions. Make sure subscriber IDs exist
        if sub1_id:
            add_subscription(cursor, sub1_id, mag_python_id, "2026-12-31")
            add_subscription(cursor, sub1_id, mag_wildlife_id, "2026-06-30")

        if sub2_id:
            add_subscription(cursor, sub2_id, mag_wellness_id, "2026-09-01")

        if sub3_id:
            add_subscription(cursor, sub3_id, mag_python_id, "2027-01-15")

        try:
            conn.commit()
            print("Changes committed.")
        except sqlite3.Error as e:
            print("Commit error:", e)
            
            # Task 4: Write SQL Queries
        # 1) to retrieve all information from the subscribers table.
        try:
            cursor.execute("SELECT * FROM subscribers;")
            rows = cursor.fetchall()
            print("\nTask 4.1 - All subscribers:")
            for row in rows:
                print(row)
        except sqlite3.Error as e:
            print("Task 4.1 SQL error:", e)

        # 2) to retrieve all magazines sorted by name
        try:
            cursor.execute("SELECT * FROM magazines ORDER BY name;")
            rows = cursor.fetchall()
            print("\nTask 4.2 - All magazines sorted by name:")
            for row in rows:
                print(row)
        except sqlite3.Error as e:
            print("Task 4.2 SQL error:", e)

        # 3) to find magazines for a particular publisher
        publisher_name = "Nature Press"
        try:
            cursor.execute("""
                SELECT m.magazine_id, m.name, p.name
                FROM magazines m
                JOIN publishers p ON m.publisher_id = p.publisher_id
                WHERE p.name = ?
                ORDER BY m.name;
            """, (publisher_name,))
            rows = cursor.fetchall()
            print(f"\nTask 4.3 - Magazines for publisher '{publisher_name}':")
            for row in rows:
                print(row)
        except sqlite3.Error as e:
            print("Task 4.3 SQL error:", e)

    finally:
        try:
            conn.close()
            print("Connection closed.")
        except Exception:
            pass

if __name__ == "__main__":
    main()