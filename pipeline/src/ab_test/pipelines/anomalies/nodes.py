import numpy as np
import pandas as pd


def find_anomalies(orders: pd.DataFrame, percentile: int) -> pd.DataFrame:
    orders_by_user = orders.groupby('visitor_id')['transaction_id'].count()
    orders_limit = np.percentile(orders_by_user, percentile)
    revenue_limit = np.percentile(orders['revenue'], percentile)

    many_orders = pd.DataFrame({'visitor_id': orders_by_user[orders_by_user > orders_limit].index, 'reason': 'too many orders'})
    expensive = pd.DataFrame({'visitor_id': orders[orders['revenue'] > revenue_limit]['visitor_id'].unique(), 'reason': 'expensive order'})

    return pd.concat([many_orders, expensive]).drop_duplicates('visitor_id')


def filter_anomalies(orders: pd.DataFrame, anomalies: pd.DataFrame) -> pd.DataFrame:
    return orders[~orders['visitor_id'].isin(anomalies['visitor_id'])]
