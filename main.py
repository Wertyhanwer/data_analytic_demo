import multiprocessing as mp

from core.json_handler.json_handler_controller import JsonHandlerController
from core.xlsx_handler.xlsx_handler_controller import XlsxHandlerController
from core.data_analyzer.data_analyzer import DataAnalyzer
from core.data_predictor.predictor import Predictor
from gui.visualizer.visualizer import Visualizer
from config import config

def print_answers(data_analyzer: DataAnalyzer):
    """Печатает в консоль результаты аналитики по ТЗ."""
    print("Определить топ-5 наиболее популярных услуг по количеству заказов: ", end="\n\n")
    print(data_analyzer.top_5_services_by_orders(), end="\n\n\n")

    print("Рассчитать среднюю сумму транзакций по каждому городу: ", end="\n\n")
    print(data_analyzer.avg_transaction_amount_by_city(), end="\n\n\n")

    print("Определить услугу с наибольшей выручкой (по сумме amount): ", end="\n\n")
    print(data_analyzer.top_service_by_revenue(), end="\n\n\n")

    print("Вычислить процент транзакций по способам оплаты (наличные, банковский перевод и т. д.): ", end="\n\n")
    print(data_analyzer.payment_method_share_percent(), end="\n\n\n")

    print("Рассчитать выручку за последний месяц (по сумме amount): ", end="\n\n")
    print(data_analyzer.revenue_last_month(), end="\n\n\n")

    print("Объединение данных. Объединить транзакции с клиентскими данными (по id). Создать новую колонку с уровнями активов.\nПровести анализ по уровням активов и определить, какие категории клиентов приносят наибольшую выручку: ", end="\n\n")
    print(data_analyzer.top_assets_level_by_revenue(), end="\n\n\n")

def show_plots(data_analyzer: DataAnalyzer):
    """Запускает построение графиков анализа в отдельных процессах."""
    mp.Process(target=Visualizer.plot_amount_distribution, args=(data_analyzer.amount_series(),)).start()
    mp.Process(target=Visualizer.plot_revenue_by_service, args=(data_analyzer.revenue_by_service(),)).start()
    mp.Process(target=Visualizer.plot_avg_amount_vs_age, args=(data_analyzer.avg_amount_by_age(),)).start()

def predict_and_show_plot(transactions_data):
    """Строит модель прогноза и запускает график истории с прогнозом."""
    predictor = Predictor(transactions_data)
    predictor.learn()
    predict = predictor.predict_for_a_month()
    monthly = predictor.monthly

    mp.Process(target=Visualizer.plot_monthly_with_forecast, args=(monthly, predict)).start()

def main(config):
    """Точка входа: загружает данные, выполняет анализ, визуализацию и прогноз."""

    clients_data_json_controller = JsonHandlerController(config.path_to_json)
    transactions_data_xlsx_controller = XlsxHandlerController(config.path_to_xlsx)

    clients_data = clients_data_json_controller.data
    transactions_data = transactions_data_xlsx_controller.data

    data_analyzer = DataAnalyzer(clients_data=clients_data, transactions_data=transactions_data)
    print_answers(data_analyzer)
    show_plots(data_analyzer)
    predict_and_show_plot(transactions_data)



if __name__ == "__main__":
    main(config)