import pandas as pd
import numpy as np
from pandas import DataFrame
from core.base_handler import BaseHandlerController


class XlsxHandlerController(BaseHandlerController):
    """Контроллер чтения и нормализации транзакций из XLSX-файла."""

    def _init_parse(self) -> DataFrame:
        """Считывает XLSX-файл в DataFrame."""
        try:
            self._data = pd.read_excel(self._path)
        except Exception as e:
            print("pandas.read_excel упал:")
            print(type(e).__name__, e)
            self._data = pd.DataFrame()

        return self._data

    def _normalize_data(self):
        """Запускает последовательную нормализацию всех полей транзакций."""
        self._normalize_transaction_date()
        self._normalize_transaction_id()
        self._normalize_client_id()
        self._normalize_service()
        self._normalize_amount()
        self._normalize_payment_method()
        self._normalize_city()
        self._normalize_consultant()

    def _normalize_transaction_date(self):
        """Приводит даты транзакций к datetime и удаляет невалидные значения."""
        if "transaction_date" not in self._data.columns:
            return
        self._data["transaction_date"] = pd.to_datetime(
            self._data["transaction_date"],
            errors="coerce"
        )
        self._data = self._data[self._data["transaction_date"].notna()]

    def _normalize_transaction_id(self):
        """Очищает идентификатор транзакции и удаляет пустые значения."""
        if "transaction_id" not in self._data.columns:
            return
        self._data["transaction_id"] = self._data["transaction_id"].astype("string")
        self._data = self._data[
            self._data["transaction_id"].notna() &
            self._data["transaction_id"].str.strip().ne("")
        ]

    def _normalize_client_id(self):
        """Очищает идентификатор клиента и удаляет пустые значения."""
        if "client_id" not in self._data.columns:
            return
        self._data["client_id"] = self._data["client_id"].astype("string")
        self._data = self._data[
            self._data["client_id"].notna() &
            self._data["client_id"].str.strip().ne("")
        ]

    def _normalize_service(self):
        """Очищает поле услуги и удаляет строки с неизвестной услугой."""
        if "service" not in self._data.columns:
            return
        self._data["service"] = self._data["service"].astype("string").str.strip()
        self._data = self._data[self._data["service"].notna()]
        self._data = self._data[self._data["service"] != "Неизвестная услуга"]

    def _normalize_amount(self):
        """Приводит сумму к числу и удаляет нечисловые, бесконечные и отрицательные значения."""
        if "amount" not in self._data.columns:
            return
        self._data["amount"] = pd.to_numeric(self._data["amount"], errors="coerce")
        good_amount = self._data["amount"].notna() & np.isfinite(self._data["amount"]) & (self._data["amount"] >= 0)
        self._data = self._data[good_amount]

    def _normalize_payment_method(self):
        """Очищает способ оплаты и удаляет неизвестные значения."""
        if "payment_method" not in self._data.columns:
            return
        self._data["payment_method"] = self._data["payment_method"].astype("string").str.strip()
        self._data = self._data[self._data["payment_method"].notna()]
        self._data = self._data[self._data["payment_method"] != "Неизвестно"]

    def _normalize_city(self):
        """Очищает название города и удаляет неизвестные значения."""
        if "city" not in self._data.columns:
            return
        self._data["city"] = self._data["city"].astype("string").str.strip()
        self._data = self._data[self._data["city"].notna()]
        self._data = self._data[self._data["city"] != "Неизвестный город"]

    def _normalize_consultant(self):
        """Очищает имя консультанта и удаляет неизвестные значения."""
        if "consultant" not in self._data.columns:
            return
        self._data["consultant"] = self._data["consultant"].astype("string").str.strip()
        self._data = self._data[self._data["consultant"].notna()]
        self._data = self._data[self._data["consultant"] != "Неизвестный консультант"]

