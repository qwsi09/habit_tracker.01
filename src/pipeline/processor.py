
from src.decorators.tools import log_calls, count_calls, measure_time


class Pipeline:
    """Класс для последовательной обработки привычек."""

    def __init__(self):
        self.steps = []

    def add_step(self, function):
        """Добавить действие в конвейер."""
        self.steps.append(function)

    @log_calls
    @count_calls
    @measure_time
    def run(self, habits):
        """Выполнить все действия по очереди."""

        result = habits

        for step in self.steps:
            result = list(filter(step, result))

        return result
