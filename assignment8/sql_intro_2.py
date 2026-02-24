import sqlite3
import pandas as pd

def main():
    # Read data into a DataFrame
    sql_statement = """
        SELECT
            line_items.line_item_id,
            line_items.quantity,
            line_items.product_id,
            products.product_name,
            products.price
        FROM line_items
        JOIN products
            ON line_items.product_id = products.product_id;
    """

    try:
        with sqlite3.connect("../db/lesson.db") as conn:
            df = pd.read_sql_query(sql_statement, conn)

            print("\nFirst 5 rows of joined data:")
            print(df.head())

            # Add a column to the DataFrame called "total"
            df["total"] = df["quantity"] * df["price"]

            print("\nFirst 5 rows after adding total column: ")
            print(df.head())

            # Add groupby() code to group by the product_id. Use an agg() method.
            summary_df = (
                df.groupby("product_id")
                  .agg({
                      "line_item_id": "count",
                      "total": "sum",
                      "product_name": "first"
                  })
                  .reset_index()
            )

            print("\nFirst 5 rows after groupby + agg:")
            print(summary_df.head())

            # Sort the DataFrame by the product_name column.
            summary_df = summary_df.sort_values(by="product_name")

            # to write this DataFrame to a file order_summary.csv
            summary_df.to_csv("order_summary.csv", index=False)
            print("\nWrote order_summary.csv")

            print("\nFirst 5 rows of final sorted summary:")
            print(summary_df.head())

    except sqlite3.Error as e:
        print("Database connection error:", e)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()