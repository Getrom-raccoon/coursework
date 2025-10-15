import json

import pytest

from src.services import investment_bank


@pytest.mark.parametrize(
    "month, transactions, limit, expected_total",
    [
        (
            "2025-09",
            [
                {"Дата операции": "2025-09-10", "Сумма операции": 100},
                {"Дата операции": "2025-09-15", "Сумма операции": 200},
            ],
            50,
            0,
        ),
        (
            "2025-09",
            [
                {"Дата операции": "2025-09-10", "Сумма операции": 123.45},
                {"Дата операции": "2025-09-15", "Сумма операции": 87.00},
            ],
            10,
            9.55,
        ),
        (
            "2025-09",
            [
                {"Дата операции": "2025-08-10", "Сумма операции": 50},
                {"Дата операции": "2025-09-10", "Сумма операции": 75},
            ],
            50,
            25.0,
        ),
        ("2025-09", [], 50, 0),
        (
            "2025-09",
            [
                {"Дата операции": "2025-09-10", "Сумма операции": -123},
                {"Дата операции": "2025-09-15", "Сумма операции": -87},
            ],
            10,
            10,
        ),
    ],
)
def test_investment_bank_param(month, transactions, limit, expected_total):
    result_json = investment_bank(month, transactions, limit)
    result = json.loads(result_json)
    assert result["month"] == month
    assert result["limit"] == limit
    assert abs(result["total_saved"] - expected_total) < 0.01
