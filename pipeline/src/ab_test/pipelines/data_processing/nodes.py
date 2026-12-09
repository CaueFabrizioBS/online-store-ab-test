import pandas as pd


def clean_orders(orders: pd.DataFrame) -> pd.DataFrame:
    orders = orders.rename(columns={'transactionId': 'transaction_id', 'visitorId': 'visitor_id'})

    # Users that bought in both groups saw the two versions of the site, so their orders are left out
    groups_per_user = orders.groupby('visitor_id')['group'].nunique()
    users_in_both = groups_per_user[groups_per_user > 1].index

    return orders[~orders['visitor_id'].isin(users_in_both)]
