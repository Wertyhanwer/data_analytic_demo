import pandas as pd
from pandas import DataFrame, Series


class DataAnalyzer:
    """Выполняет расчеты и аналитику по данным"""

    def __init__(self, clients_data: DataFrame, transactions_data: DataFrame):
        """Инициализирует анализатор данными клиентов и транзакций."""
        self._clients = clients_data
        self._transactions_data = transactions_data

    def top_5_services_by_orders(self) -> DataFrame:
        """Возвращает топ-5 услуг по количеству заказов."""
        result = (
            self._transactions_data["service"]
            .value_counts()
            .head(5)
            .rename_axis("Услуги")
            .reset_index(name="Количество заказов")
        )
        return result

    def avg_transaction_amount_by_city(self) -> DataFrame:
        """Возвращает среднюю сумму транзакции по каждому городу."""
        result = (
            self._transactions_data
            .groupby("city", as_index=False)["amount"]
            .mean()
            .rename(columns={"city": "Город", "amount": "Средняя сумма"})
        )
        return result

    def top_service_by_revenue(self) -> DataFrame:
        """Возвращает услугу с максимальной суммарной выручкой."""
        revenue_by_service = (
            self._transactions_data
            .groupby("service", as_index=False)["amount"]
            .sum()
            .rename(columns={"service": "Услуга", "amount": "Выручка"})
        )

        top1 = revenue_by_service.loc[revenue_by_service["Выручка"].idxmax(), ["Услуга", "Выручка"]]
        return top1.to_frame().T

    def payment_method_share_percent(self) -> DataFrame:
        """Возвращает процентное распределение транзакций по способам оплаты."""
        shares = (
            self._transactions_data["payment_method"]
            .value_counts(normalize=True)
            .mul(100)
            .round(2)
            .rename_axis("Способ оплаты")
            .reset_index(name="Процент транзакций")
        )
        return shares

    def revenue_last_month(self) -> float:
        """Возвращает суммарную выручку за последний месяц в данных."""
        d = pd.to_datetime(self._transactions_data["transaction_date"])

        last_month = d.max().to_period("M")
        start = last_month.to_timestamp(how="start")
        end = last_month.to_timestamp(how="end")

        mask = (d >= start) & (d <= end)
        return float(self._transactions_data.loc[mask, "amount"].sum())

    def top_assets_level_by_revenue(self) -> DataFrame:
        """Возвращает категорию уровня активов с максимальной выручкой."""
        merged = self._merge_and_create_new_column_asset_levels()

        revenue_by_level = (
            merged.groupby("Уровень активов", as_index=False)["amount"]
            .sum()
            .rename(columns={"amount": "Выручка"})
        )

        i = revenue_by_level["Выручка"].idxmax()
        return revenue_by_level.loc[[i]]

    def _merge_and_create_new_column_asset_levels(self) -> DataFrame:
        """Объединяет таблицы и добавляет колонку категорий уровня активов."""
        merged = self._merge_by_client_id()
        self._create_new_column_asset_levels(merged)
        return merged

    def _merge_by_client_id(self) -> DataFrame:
        """Объединяет транзакции и клиентов по идентификатору клиента."""
        result = self._transactions_data.merge(
            self._clients,
            how="left",
            left_on="client_id",
            right_on="id",
        )
        return result

    @staticmethod
    def _create_new_column_asset_levels(merged):
        """Создает в объединенной таблице колонку с категориями уровня активов."""
        merged["Уровень активов"] = pd.cut(
        merged["net_worth"],
        bins=[float("-inf"), 100_000, 1_000_000, float("inf")],
        labels=["Низкий капитал (<100 000)", "Средний капитал (100 000 - 1 000 000)",
                "Высокий капитал (>1 000 000)"],
        right=True,
        include_lowest=True,
    )

    def amount_series(self) -> Series:
        """Возвращает серию сумм транзакций."""
        return self._transactions_data["amount"]

    def revenue_by_service(self) -> DataFrame:
        """Возвращает таблицу выручки по услугам."""
        return (
            self._transactions_data
            .groupby("service", as_index=False)["amount"]
            .sum()
            .rename(columns={"service": "Услуга", "amount": "Выручка"})
        )

    def avg_amount_by_age(self) -> DataFrame:
        """Возвращает среднюю сумму транзакции по возрастам клиентов."""
        merged = self._merge_by_client_id()
        return (
            merged
            .groupby("age", as_index=False)["amount"]
            .mean()
            .rename(columns={"age": "Возраст", "amount": "Средняя сумма"})
            .sort_values("Возраст")
        )