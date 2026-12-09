import numpy as np
import pandas as pd
from scipy import stats as st


def conversion_sample(orders: pd.DataFrame, visits: pd.DataFrame, group: str) -> pd.Series:
    # One value per visit: the orders of each buyer, and zeros for the visits that didn't buy
    orders_per_user = orders[orders['group'] == group].groupby('visitor_id')['transaction_id'].count()
    visits_without_orders = visits[visits['group'] == group]['visits'].sum() - len(orders_per_user)
    return pd.concat([orders_per_user, pd.Series(0, index=np.arange(visits_without_orders))])


def run_tests(orders: pd.DataFrame, visits: pd.DataFrame, anomalous_users: pd.DataFrame, alpha: float) -> pd.DataFrame:
    filtered = orders[~orders['visitor_id'].isin(anomalous_users['visitor_id'])]
    results = []

    for data_name, df in {'raw': orders, 'filtered': filtered}.items():
        sample_a = conversion_sample(df, visits, 'A')
        sample_b = conversion_sample(df, visits, 'B')
        revenue_a = df[df['group'] == 'A']['revenue']
        revenue_b = df[df['group'] == 'B']['revenue']

        for metric, a, b in [('conversion', sample_a, sample_b), ('average order size', revenue_a, revenue_b)]:
            p_value = st.mannwhitneyu(a, b, alternative='two-sided').pvalue
            results.append({
                'metric': metric,
                'data': data_name,
                'p_value': round(p_value, 4),
                'b_vs_a': round(b.mean() / a.mean() - 1, 3),
                'significant': p_value < alpha,
            })

    return pd.DataFrame(results)


def revenue_per_visit(orders: pd.DataFrame, visits: pd.DataFrame, anomalous_users: pd.DataFrame) -> pd.DataFrame:
    filtered = orders[~orders['visitor_id'].isin(anomalous_users['visitor_id'])]
    visits_by_group = visits.groupby('group')['visits'].sum()

    return pd.DataFrame({
        'raw': orders.groupby('group')['revenue'].sum() / visits_by_group,
        'filtered': filtered.groupby('group')['revenue'].sum() / visits_by_group,
    }).round(2)
