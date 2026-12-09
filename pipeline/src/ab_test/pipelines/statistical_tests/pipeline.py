from kedro.pipeline import Pipeline, node, pipeline

from .nodes import revenue_per_visit, run_tests


def create_pipeline(**kwargs) -> Pipeline:
    return pipeline([
        node(run_tests, ['orders_clean', 'visits_raw', 'anomalous_users', 'params:alpha'], 'test_results', name='run_tests'),
        node(revenue_per_visit, ['orders_clean', 'visits_raw', 'anomalous_users'], 'revenue_per_visit', name='revenue_per_visit'),
    ])
