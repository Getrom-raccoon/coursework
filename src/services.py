import json
import logging
from datetime import datetime
from typing import Any, Dict, List

logging.basicConfig(level=logging.INFO)


def investment_bank(month: str, transactions: List[Dict[str, Any]], limit: int) -> str:
    """
    Рассчитывает сумму, которую можно было бы накопить в 'Инвесткопилку' за указанный месяц.
    Возвращает корректный JSON-ответ согласно ТЗ.
    """
    total_rounded = 0.0
    for tx in transactions:
        # Проверка месяца и корректности данных
        try:
            date_obj = datetime.strptime(tx.get("Дата операции", ""), "%Y-%m-%d")
            if date_obj.strftime("%Y-%m") != month:
                continue
            amount = abs(float(tx.get("Сумма операции", 0)))
            rounded = (limit - amount % limit) if (amount % limit > 0) else 0
            total_rounded += rounded
            logging.debug(f"Транзакция на {amount}: округление +{rounded}₽")
        except Exception as e:
            logging.warning(f"Ошибка парсинга транзакции {tx}: {e}")
    total_rounded = float(total_rounded)
    logging.info(f"Инвесткопилка за {month}: итог {total_rounded}₽ при шаге {limit}")
    result = {"month": month, "limit": limit, "total_saved": total_rounded}
    return json.dumps(result, ensure_ascii=False, indent=2)
