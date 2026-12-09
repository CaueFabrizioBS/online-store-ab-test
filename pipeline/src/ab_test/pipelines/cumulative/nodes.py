import pandas as pd


def cumulative_metrics(orders: pd.DataFrame, visits: pd.DataFrame) -> pd.DataFrame:
    # Orders and revenue of each day in each group, joined to the visits (which have every day)
    daily = orders.groupby(['date', 'group']).agg(orders=('transaction_id', 'count'), revenue=('revenue', 'sum')).reset_index()
    daily = visits.merge(daily, on=['date', 'group'], how='left').fillna(0)

    # Running sum day after day, separately for A and B
    cumulative = daily[['date', 'group']].copy()
    cumulative[['visits', 'orders', 'revenue']] = daily.groupby('group')[['visits', 'orders', 'revenue']].cumsum()
    cumulative['avg_order'] = cumulative['revenue'] / cumulative['orders']
    cumulative['conversion'] = cumulative['orders'] / cumulative['visits']

    return cumulative.sort_values(['group', 'date'])
