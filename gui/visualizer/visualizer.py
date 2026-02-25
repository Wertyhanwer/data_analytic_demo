import matplotlib.pyplot as plt
import pandas as pd
from pandas import DataFrame, Series

class Visualizer:
    """Набор статических методов для построения графиков по результатам анализа."""

    @staticmethod
    def plot_amount_distribution(amount: Series, bins: int = 30) -> None:
        """Строит гистограмму распределения сумм транзакций."""
        plt.figure()
        amount.plot.hist(bins=bins)
        plt.title("Распределение сумм транзакций")
        plt.xlabel("amount")
        plt.ylabel("count")
        plt.tight_layout()
        plt.show()

    @staticmethod
    def plot_revenue_by_service(revenue_by_service: DataFrame) -> None:
        """Строит горизонтальную диаграмму выручки по услугам."""
        fig, ax = plt.subplots()
        revenue_by_service = revenue_by_service.sort_values("Выручка")

        revenue_by_service.plot.barh(
            x="Услуга",
            y="Выручка",
            legend=False,
            ax=ax,
        )

        ax.set_title("Выручка по услугам")
        ax.set_xlabel("Выручка")
        ax.set_ylabel("Услуга")
        fig.tight_layout()
        plt.show()

    @staticmethod
    def plot_avg_amount_vs_age(avg_amount_by_age: DataFrame) -> None:
        """Строит график средней суммы транзакции в зависимости от возраста."""
        fig, ax = plt.subplots()

        avg_amount_by_age.plot.scatter(
            x="Возраст",
            y="Средняя сумма",
            ax=ax,
        )

        ax.set_title("Средняя сумма транзакции vs возраст")
        ax.set_xlabel("Возраст")
        ax.set_ylabel("Средняя сумма")
        fig.tight_layout()
        plt.show()

    @staticmethod
    def plot_monthly_with_forecast(monthly: Series, forecast_value: float) -> None:
        """Строит историю помесячных значений и точку прогноза на следующий месяц."""
        fig, ax = plt.subplots()
        monthly = monthly.dropna().sort_index()

        ax.plot(monthly.index, monthly.values, marker="o", label="История")

        last_ts = monthly.index[-1]
        next_month_ts = last_ts + pd.offsets.MonthEnd(1)

        ax.plot(
            [last_ts, next_month_ts],
            [monthly.values[-1], forecast_value],
            color="red",
            marker="o",
            label="Прогноз",
        )

        ax.set_title("Спрос по месяцам + прогноз на следующий месяц")
        ax.set_xlabel("Месяц")
        ax.set_ylabel("Спрос")
        ax.legend()
        fig.autofmt_xdate()
        fig.tight_layout()
        plt.show()