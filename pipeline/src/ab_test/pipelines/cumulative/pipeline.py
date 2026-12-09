from kedro.pipeline import Pipeline, node, pipeline

from .nodes import cumulative_metrics


def create_pipeline(**kwargs) -> Pipeline:
    return pipeline([
        node(cumulative_metrics, ['orders_clean', 'visits_raw'], 'cumulative_by_day', name='cumulative_metrics'),
    ])
