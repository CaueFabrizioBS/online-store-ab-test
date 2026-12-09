from kedro.pipeline import Pipeline, node, pipeline

from .nodes import find_anomalies, filter_anomalies


def create_pipeline(**kwargs) -> Pipeline:
    return pipeline([
        node(find_anomalies, ['orders_clean', 'params:anomaly_percentile'], 'anomalous_users', name='find_anomalies'),
        node(filter_anomalies, ['orders_clean', 'anomalous_users'], 'orders_filtered', name='filter_anomalies'),
    ])

