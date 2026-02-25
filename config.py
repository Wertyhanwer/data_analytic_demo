
from dataclasses import dataclass


@dataclass
class Config:
    """Конфигурация путей к входным файлам проекта."""

    path_to_json = "clients_data.json"
    path_to_xlsx = "transactions_data.xlsx"


config = Config()