from __future__ import annotations

from abc import ABC, abstractmethod
import pandas as pd
from pandas import DataFrame


class BaseHandlerController(ABC):
    """Базовый абстрактный контроллер для чтения и нормализации табличных данных."""

    def __init__(self, path: str):
        """Инициализирует контроллер, считывает и нормализует данные из источника."""
        self._path = path
        self._data: DataFrame = pd.DataFrame()

        self._init_parse()
        if self._data is not None and not self._data.empty:
            self._normalize_data()

    @abstractmethod
    def _init_parse(self) -> DataFrame:
        """Считывает исходные данные в DataFrame."""
        raise NotImplementedError

    @abstractmethod
    def _normalize_data(self) -> None:
        """Очищает и нормализует внутренний DataFrame."""
        raise NotImplementedError

    @property
    def data(self) -> DataFrame:
        """Возвращает копию нормализованных данных."""
        return self._data.copy()
