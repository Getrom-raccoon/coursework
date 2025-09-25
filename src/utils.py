import pandas as pd


def read_transactions(filepath: str) -> pd.DataFrame:
    """
    Считывает Excel с транзакциями и возвращает DataFrame.
    """
    df = pd.read_excel(filepath)
    return df
