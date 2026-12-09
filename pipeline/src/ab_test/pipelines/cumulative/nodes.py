import duckdb
import pandas as pd


def cumulative_metrics(orders: pd.DataFrame, visits: pd.DataFrame) -> pd.DataFrame:
    # SQL: totals of each day, then a running sum inside each group with a window function
    con = duckdb.connect()
    con.register('orders', orders)
    con.register('visits', visits)
    query = """
        WITH daily AS (
            SELECT
                v.date,
                v."group",
                v.visits,
                COUNT(o.transaction_id) AS orders,
                COALESCE(SUM(o.revenue), 0) AS revenue
            FROM visits AS v
            LEFT JOIN orders AS o
                ON o.date = v.date AND o."group" = v."group"
            GROUP BY v.date, v."group", v.visits
        )
        SELECT
            date,
            "group",
            SUM(visits) OVER w AS visits,
            SUM(orders) OVER w AS orders,
            SUM(revenue) OVER w AS revenue,
            SUM(revenue) OVER w / SUM(orders) OVER w AS avg_order,
            SUM(orders) OVER w / SUM(visits) OVER w AS conversion
        FROM daily
        WINDOW w AS (PARTITION BY "group" ORDER BY date)
        ORDER BY "group", date
    """
    return con.sql(query).df()
