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
            "Сумма": [100, 50, 200, 150, 60],
        }
    )


def test_spending_by_category_no_date(sample_transactions):
    result = spending_by_category(sample_transactions, "Еда")
    expected_dates = pd.to_datetime(["2025-07-15", "2025-08-10", "2025-09-20"])
    assert all(result["Дата операции"].isin(expected_dates))
    assert all(result["Категория"] == "Еда")


def test_spending_by_category_with_date(sample_transactions):
    result = spending_by_category(sample_transactions, "Транспорт", date="2025-07-01")
    expected_dates = pd.to_datetime(["2025-03-01", "2025-07-15"])
    expected_dates = pd.to_datetime(["2025-07-15"])
    assert all(result["Дата операции"].isin(expected_dates))
    assert all(result["Категория"] == "Транспорт")


def test_spending_by_category_no_matches(sample_transactions):
    result = spending_by_category(sample_transactions, "Одежда")
    assert result.empty
