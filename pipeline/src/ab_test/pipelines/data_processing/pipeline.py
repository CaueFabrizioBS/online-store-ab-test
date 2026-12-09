from kedro.pipeline import Pipeline, node, pipeline

from .nodes import clean_orders


def create_pipeline(**kwargs) -> Pipeline:
    return pipeline([
        node(clean_orders, 'orders_raw', 'orders_clean', name='clean_orders'),
    ])
