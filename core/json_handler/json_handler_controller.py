import pandas as pd
import numpy as np
from pandas import DataFrame
from core.base_handler import BaseHandlerController

class JsonHandlerController(BaseHandlerController):
    """Контроллер чтения и нормализации клиентских данных из JSON-файла."""

    def _init_parse(self) -> DataFrame:
        """Считывает JSON-файл в DataFrame."""
        try:
            self._data = pd.read_json(self._path, orient="records")
        except ValueError as e:
            print("pandas.read_json упал:")
            print(type(e).__name__, e)
            self._data = pd.DataFrame()

        return self._data
    
    def _normalize_data(self):
        """Запускает последовательную нормализацию клиентских полей."""
        self._normalize_data_age()
        self._normalize_data_net_worth()
        self._normalize_data_gender()
        self._normalize_data_id()

    def _normalize_data_age(self):
        """Приводит возраст к числу и удаляет невалидные значения вне диапазона 0..130."""
        if "age" not in self._data.columns:
            return
        self._data["age"] = pd.to_numeric(self._data["age"], errors="coerce")
        good_age = self._data["age"].notna() & np.isfinite(self._data["age"]) & self._data["age"].between(0, 130)
        self._data = self._data[good_age]

    def _normalize_data_net_worth(self):
        """Приводит капитал к числу и удаляет нечисловые, бесконечные и отрицательные значения."""
        if "net_worth" not in self._data.columns:
            return
        self._data["net_worth"] = pd.to_numeric(self._data["net_worth"], errors="coerce")
        good_net_worth = self._data["net_worth"].notna() & np.isfinite(self._data["net_worth"]) & (self._data["net_worth"] >= 0)
        self._data = self._data[good_net_worth]

    def _normalize_data_gender(self):
        """Нормализует пол и оставляет только допустимые значения."""
        if "gender" not in self._data.columns:
            return
        self._data["gender"] = self._data["gender"].astype("string")
        g = self._data["gender"].str.casefold()
        self._data = self._data[g.isin(["мужчина", "женщина"])]

    def _normalize_data_id(self):
        """Очищает идентификатор клиента и удаляет пустые значения."""
        if "id" not in self._data.columns:
            return
        self._data["id"] = self._data["id"].astype("string")
        self._data = self._data[
            self._data["id"].notna() &
            self._data["id"].str.strip().ne("")
            ]