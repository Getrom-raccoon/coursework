import json
import logging
from typing import Optional

import pandas as pd

logging.basicConfig(level=logging.INFO)


def spending_by_category(
    transactions: pd.DataFrame, category: str, date: Optional[str] = None
) -> str:
    """
    Возвращает JSON с тратами по определённой категории за последние 3 месяца (от указанной или текущей даты).
    """
    if date is None:
        current_date = pd.Timestamp.today()
    else:
        try:
            current_date = pd.to_datetime(date)
        except Exception:
            current_date = pd.Timestamp.today()

    start_date = current_date - pd.DateOffset(months=3)
    start_date = pd.to_datetime(start_date.date())
    end_date = pd.to_datetime(current_date.date())

    filt = (
        (transactions["Дата операции"] >= start_date)
        & (transactions["Дата операции"] <= end_date)
        & (transactions["Категория"] == category)
    )
    filtered = transactions.loc[filt]
    total_spent = (
        float(round(filtered["Сумма платежа"].sum(), 2)) if not filtered.empty else 0.0
    )
    logging.info(f"Потрачено по категории '{category}': {total_spent}")

    result = {
        "category": category,
        "period": {
            "start": start_date.strftime("%Y-%m-%d"),
            "end": current_date.strftime("%Y-%m-%d"),
        },
        "total_spent": total_spent,
        "transactions": [
            {
                "date": (
                    row["Дата операции"].strftime("%Y-%m-%d")
                    if hasattr(row["Дата операции"], "strftime")
                    else str(row["Дата операции"])
                ),
                "amount": float(round(row["Сумма платежа"], 2)),
                "description": row.get("Описание", ""),
            }
            for _, row in filtered.iterrows()
        ],
    }
    return json.dumps(result, ensure_ascii=False, indent=2)
