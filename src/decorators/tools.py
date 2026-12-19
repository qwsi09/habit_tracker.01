
import logging
import time
from functools import wraps


def log_calls(func):
    """Записывает вызов функции в лог."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        logging.info("Вызвана функция: %s", func.__name__)
        return func(*args, **kwargs)

    return wrapper


def count_calls(func):
    """Считает количество вызовов функции."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def measure_time(func):
    """Измеряет время работы функции."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()
        logging.info("Время работы: %s секунд", end - start)

        return result

    return wrapper
