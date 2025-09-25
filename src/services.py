from typing import Any, Dict, List


def investment_bank(
    month: str, transactions: List[Dict[str, Any]], limit: int
) -> float:
    """
    Рассчитывает сумму, которую можно было бы накопить в 'Инвесткопилку'.
    """
    total_rounded = 0
    for tx in transactions:
        if tx.get("Дата операции", "").startswith(month):
            amount = abs(float(tx.get("Сумма операции", 0)))
            rounded = (limit - amount % limit) if (amount % limit > 0) else 0
            total_rounded += rounded
    return round(total_rounded, 2)
