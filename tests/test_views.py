import json
from unittest.mock import patch

import pandas as pd
import pytest

from src.views import get_greeting, main_page


@pytest.mark.parametrize(
    "input_time, expected_greeting",
    [
        ("2025-09-24 06:30:00", "Доброе утро"),
        ("2025-09-24 13:00:00", "Добрый день"),
        ("2025-09-24 19:45:00", "Добрый вечер"),
        ("2025-09-24 02:15:00", "Доброй ночи"),
    ],
)
def test_get_greeting_param(input_time, expected_greeting):
    assert get_greeting(input_time) == expected_greeting


@pytest.fixture
def sample_data():
    return pd.DataFrame(
        {
            "Номер карты": ["1234", "1234", "5678", None],
            "Сумма платежа": [100, 200.5, 50, 300],
            "Дата операции": pd.to_datetime(
                ["2025-09-01", "2025-09-02", "2025-09-03", "2025-09-04"]
            ),
            "Категория": ["Food", "Transport", "Food", "Entertainment"],
            "Описание": ["Lunch", "Taxi", "Dinner", "Movie"],
        }
    )


@patch("pandas.Timestamp.today")
def test_main_page_structure_and_values(mock_today, sample_data):
    # Мокаем текущую дату для стабильности теста
    mock_today.return_value = pd.Timestamp("2025-09-24 10:00:00")

    # main_page возвращает JSON в виде строки, распарсим
    result_json = main_page(sample_data, "2025-09-24 10:00:00")
    result = json.loads(result_json)

    assert result["greeting"] == "Доброе утро"

    cards = result["cards"]
    assert len(cards) == 2
    card_1234 = next(c for c in cards if c["last_digits"] == "1234")
    assert card_1234["total_spent"] == 300.5
    assert abs(card_1234["cashback"] - 3.01) < 1e-2

    card_5678 = next(c for c in cards if c["last_digits"] == "5678")
    assert card_5678["total_spent"] == 50
    assert abs(card_5678["cashback"] - 0.5) < 1e-2

    top_trans = result["top_transactions"]
    assert len(top_trans) <= 5
    assert abs(top_trans[0]["amount"] - 300) < 1e-2

    currencies = result["currency_rates"]
    assert any(cur["currency"] == "USD" for cur in currencies)
    assert any(cur["currency"] == "EUR" for cur in currencies)

    stocks = result["stock_prices"]
    assert any(stock["stock"] == "AAPL" for stock in stocks)
    assert any(stock["stock"] == "TSLA" for stock in stocks)
