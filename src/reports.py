from typing import Optional

import pandas as pd


def spending_by_category(
    transactions: pd.DataFrame, category: str, date: Optional[str] = None
) -> pd.DataFrame:
    """
    Траты по категории за последние 3 месяца.
    """
    if date is None:
        date = pd.Timestamp.today()
    else:
        date = pd.to_datetime(date)
    end_date = date
    start_date = date - pd.DateOffset(months=3)
    filt = (
        (transactions["Дата операции"] >= start_date)
        & (transactions["Дата операции"] <= end_date)
        & (transactions["Категория"] == category)
    )
    return transactions.loc[filt]
