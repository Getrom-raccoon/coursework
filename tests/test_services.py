import pytest

from src.services import investment_bank


def test_investment_bank_exact_limit():
    transactions = [
        {"Дата операции": "2025-09-10", "Сумма операции": 100},
        {"Дата операции": "2025-09-15", "Сумма операции": 200},
    ]
    assert investment_bank("2025-09", transactions, 50) == 0


def test_investment_bank_rounding():
    transactions = [
        {"Дата операции": "2025-09-10", "Сумма операции": 123.45},
        {"Дата операции": "2025-09-15", "Сумма операции": 87.00},
    ]
    expected = 6.55 + 3.00
    assert investment_bank("2025-09", transactions, 10) == pytest.approx(expected, 0.01)


def test_investment_bank_different_month():
    transactions = [
        {"Дата операции": "2025-08-10", "Сумма операции": 50},
        {"Дата операции": "2025-09-10", "Сумма операции": 75},
    ]
    expected = 25.0
    assert investment_bank("2025-09", transactions, 50) == expected


def test_investment_bank_empty_transactions():
    assert investment_bank("2025-09", [], 50) == 0


def test_investment_bank_negative_amounts():
    transactions = [
        {"Дата операции": "2025-09-10", "Сумма операции": -123},
        {"Дата операции": "2025-09-15", "Сумма операции": -87},
    ]
    expected = 7 + 3
    assert investment_bank("2025-09", transactions, 10) == expected
