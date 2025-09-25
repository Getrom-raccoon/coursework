import tempfile
from pathlib import Path

import pandas as pd
import pytest

from src.utils import read_transactions


def test_read_transactions_valid_file():
    """Тест: корректное чтение валидного Excel-файла."""
    test_data = pd.DataFrame(
        {
            "id": [1, 2, 3],
            "amount": [100.0, -50.0, 200.5],
            "description": ["Покупка", "Возврат", "Зарплата"],
        }
    )

    with tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False) as tmp:
        test_data.to_excel(tmp.name, index=False)
        tmp_path = tmp.name

    try:
        result = read_transactions(tmp_path)
        pd.testing.assert_frame_equal(result, test_data)
    finally:
        Path(tmp_path).unlink()


def test_read_transactions_empty_file():
    """Тест: чтение пустого Excel-файла (без данных, но с колонками)."""
    empty_df = pd.DataFrame(columns=["col1", "col2"])

    with tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False) as tmp:
        empty_df.to_excel(tmp.name, index=False)
        tmp_path = tmp.name

    try:
        result = read_transactions(tmp_path)
        pd.testing.assert_frame_equal(result, empty_df)
    finally:
        Path(tmp_path).unlink()


def test_read_transactions_file_not_found():
    """Тест: обработка ошибки, если файл не существует."""
    with pytest.raises(FileNotFoundError):
        read_transactions("non_existent_file.xlsx")


def test_read_transactions_invalid_excel():
    """Тест: обработка ошибки при попытке прочитать не-Excel файл."""
    with tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False) as tmp:
        tmp.write(b"This is not an Excel file")
        tmp_path = tmp.name

    try:
        with pytest.raises(ValueError):
            read_transactions(tmp_path)
    finally:
        Path(tmp_path).unlink()
