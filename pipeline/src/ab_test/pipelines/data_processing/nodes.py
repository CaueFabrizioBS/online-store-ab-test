import duckdb
import pandas as pd


def clean_orders(orders: pd.DataFrame) -> pd.DataFrame:
    # SQL: finds the users that bought in both groups and leaves their orders out
    con = duckdb.connect()
    con.register('orders', orders)
    query = """
        WITH users_in_both AS (
            SELECT visitorId
            FROM orders
            GROUP BY visitorId
            HAVING COUNT(DISTINCT "group") > 1
        )
        SELECT
            transactionId AS transaction_id,
            visitorId AS visitor_id,
            date,
            revenue,
            "group"
        FROM orders
        WHERE visitorId NOT IN (SELECT visitorId FROM users_in_both)
    """
    return con.sql(query).df()
