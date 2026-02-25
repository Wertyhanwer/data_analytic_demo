import pandas as pd
import numpy as np
from pandas import DataFrame, Series
from sklearn.linear_model import LinearRegression


class Predictor:
    """Прогнозирует данные при помощи различных методов, в нашем случае пока только 1"""

    def __init__(self, transactions_data: DataFrame):
        """Инициализирует предиктор исходными данными."""
        self._transactions_data = transactions_data
        self._monthly = None
        self._model = None

    def learn(self):
        """Обучает линейную регрессию на помесячном ряде сумм транзакций."""
        self._monthly = self._get_transactions_by_month()
        x, y = self._get_ready_data_for_learn(self._monthly)
        self._model = LinearRegression()
        self._model.fit(x, y)

    def predict_for_a_month(self) -> float:
        """Возвращает прогноз на следующий месяц."""
        if self._monthly is None or self._model is None:
            self.learn()
        t_next = np.array([[len(self._monthly)]])
        predict = self._model.predict(t_next)[0]
        return predict

    def _get_transactions_by_month(self) -> Series:
        """Агрегирует суммы транзакций в помесячный временной ряд."""
        transactions_data = self._transactions_data.copy()
        transactions_data["transaction_date"] = pd.to_datetime(transactions_data["transaction_date"])

        monthly = (
            transactions_data.set_index("transaction_date")["amount"]
            .resample("ME")
            .sum()
        )
        return monthly

    @staticmethod
    def _get_ready_data_for_learn(monthly) -> tuple[np.ndarray, np.ndarray]:
        """Готовит признаки для обучения модели по временному ряду."""
        y = monthly.values
        t = np.arange(len(monthly))
        x = t.reshape(-1, 1)
        return x, y

    @property
    def monthly(self):
        """Возвращает копию рассчитанного помесячного ряда."""
        if not self._monthly is None:
            return self._monthly.copy()

