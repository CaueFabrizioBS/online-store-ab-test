from kedro.pipeline import Pipeline, node, pipeline

from .nodes import rank_hypotheses


def create_pipeline(**kwargs) -> Pipeline:
    return pipeline([
        node(rank_hypotheses, 'hypotheses_raw', 'hypotheses_ranked', name='rank_hypotheses'),
    ])
