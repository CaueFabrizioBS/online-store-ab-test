import pandas as pd


def rank_hypotheses(hypotheses: pd.DataFrame) -> pd.DataFrame:
    hypotheses = hypotheses.copy()
    hypotheses.columns = hypotheses.columns.str.lower()

    hypotheses['ice'] = hypotheses['impact'] * hypotheses['confidence'] / hypotheses['effort']
    hypotheses['rice'] = hypotheses['reach'] * hypotheses['ice']
    hypotheses['ice_rank'] = hypotheses['ice'].rank(ascending=False, method='first').astype(int)
    hypotheses['rice_rank'] = hypotheses['rice'].rank(ascending=False, method='first').astype(int)

    return hypotheses.sort_values('rice_rank').round(2)
