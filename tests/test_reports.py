import json
from unittest.mock import patch

import pandas as pd
import pytest

from src.reports import spending_by_category


@pytest.fixture
def sample_transactions():
    return pd.DataFrame(
        {
            "Дата операции": pd.to_datetime(
                ["2025-06-01", "2025-07-15", "2025-08-10", "2025-09-20", "2025-03-01"]
            ),
            "Категория": ["Еда", "Транспорт", "Еда", "Еда", "Транспорт"],
            "Сумма платежа": [100, 50, 200, 150, 60],
            "Описание": ["", "", "", "", ""],
        }
    )


@pytest.mark.parametrize(
    "category, date, expected_count",
    [
        ("Еда", None, 2),
        ("Транспорт", "2025-07-01", 0),
        ("Одежда", None, 0),
    ],
)
@patch("pandas.Timestamp.today")
def test_spending_by_category_param(
    mock_today, sample_transactions, category, date, expected_count
):
    mock_today.return_value = pd.Timestamp("2025-09-24")
    res_json = spending_by_category(sample_transactions, category, date)
    res = json.loads(res_json)
    assert res["category"] == category
    assert len(res["transactions"]) == expected_count
