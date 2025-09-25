from datetime import datetime

import pandas as pd


def get_greeting(date_str: str) -> str:
    """
    Возвращает приветствие по времени суток.
    """
    hour = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S").hour
    if 5 <= hour < 12:
        return "Доброе утро"
    elif 12 <= hour < 18:
        return "Добрый день"
    elif 18 <= hour < 23:
        return "Добрый вечер"
    else:
        return "Доброй ночи"


def main_page(data: pd.DataFrame, date_str: str) -> dict:
    """
    Формирует JSON для главной страницы.
    """
    greeting = get_greeting(date_str)
    cards = []
    for card in data["Номер карты"].dropna().unique():
        card_data = data[data["Номер карты"] == card]
        spent = card_data["Сумма платежа"].sum()
        cashback = round(spent / 100, 2)
        cards.append(
            {
                "last_digits": str(card),
                "total_spent": round(spent, 2),
                "cashback": cashback,
            }
        )
    top_transactions = data.nlargest(5, "Сумма платежа")[
        ["Дата операции", "Сумма платежа", "Категория", "Описание"]
    ]
    top_list = []
    for idx, row in top_transactions.iterrows():
        top_list.append(
            {
                "date": str(row["Дата операции"]),
                "amount": round(row["Сумма платежа"], 2),
                "category": row["Категория"],
                "description": row["Описание"],
            }
        )

    currency_rates = [
        {"currency": "USD", "rate": 93.21},
        {"currency": "EUR", "rate": 102.08},
    ]
    stock_prices = [
        {"stock": "AAPL", "price": 195.12},
        {"stock": "AMZN", "price": 1711.18},
        {"stock": "GOOGL", "price": 2242.39},
        {"stock": "MSFT", "price": 366.71},
        {"stock": "TSLA", "price": 307.08},
    ]
    return {
        "greeting": greeting,
        "cards": cards,
        "top_transactions": top_list,
        "currency_rates": currency_rates,
        "stock_prices": stock_prices,
    }
