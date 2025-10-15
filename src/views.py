import json
import logging
from datetime import datetime

import pandas as pd

logging.basicConfig(level=logging.INFO)


def get_greeting(date_str: str) -> str:
    try:
        hour = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S").hour
        logging.debug(f"Получен час из строки: {hour}")
    except Exception as e:
        logging.error(f"Ошибка преобразования даты: {date_str}, {e}")
        hour = 0
    if 5 <= hour < 12:
        return "Доброе утро"
    elif 12 <= hour < 18:
        return "Добрый день"
    elif 18 <= hour < 23:
        return "Добрый вечер"
    else:
        return "Доброй ночи"


def main_page(data: pd.DataFrame, date_str: str) -> str:
    logging.info("Формируется JSON-ответ для главной страницы")
    greeting = get_greeting(date_str)
    cards = []
    for card in data["Номер карты"].dropna().unique():
        card_str = str(card)
        last_digits = card_str[-4:]
        card_data = data[data["Номер карты"] == card]
        spent = card_data["Сумма платежа"].sum()
        cashback = round(spent / 100, 2)
        cards.append(
            {
                "last_digits": last_digits,
                "total_spent": round(spent, 2),
                "cashback": cashback,
            }
        )
        logging.debug(
            f"Карта {last_digits}: суммарные расходы {spent}, кешбэк {cashback}"
        )

    top_transactions = data.nlargest(5, "Сумма платежа")[
        ["Дата операции", "Сумма платежа", "Категория", "Описание"]
    ]
    top_list = []
    for idx, row in top_transactions.iterrows():
        try:
            date_formatted = pd.to_datetime(row["Дата операции"]).strftime("%d.%m.%Y")
        except Exception as e:
            date_formatted = str(row["Дата операции"])
            logging.warning(
                f"Не удалось преобразовать дату: {row['Дата операции']}, {e}"
            )
        top_list.append(
            {
                "date": date_formatted,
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
    result = {
        "greeting": greeting,
        "cards": cards,
        "top_transactions": top_list,
        "currency_rates": currency_rates,
        "stock_prices": stock_prices,
    }
    logging.info("JSON-ответ успешно сформирован")
    return json.dumps(result, ensure_ascii=False, indent=2)
