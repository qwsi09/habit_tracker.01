
from src.logger import setup_logger
import logging
import argparse
import sys

from src.file_manager import load_data, save_data
from src.habit import Habit
from src.tracker import HabitTracker
from src.factories.transformers import filter_done, filter_name
from src.pipeline.processor import Pipeline


def main():
    """Главная функция программы."""

    parser = argparse.ArgumentParser(
        description="Трекер привычек"
    )

    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    parser.add_argument(
        "--mode",
        choices=["show", "filter"],
        required=True
    )

    parser.add_argument("--verbose", action="store_true")

    # Дополнительные аргументы для привычек
    parser.add_argument(
        "--status",
        choices=["done", "not-done", "all"],
        default="all"
    )

    parser.add_argument("--name", default="")

    args = parser.parse_args()

    setup_logger(args.verbose)
    logging.info("Программа запущена")

    try:
        # Читаем данные из файла
        data = load_data(args.input)

        # Создаём трекер
        tracker = HabitTracker.from_list(data)

        # Первый режим: показать привычки
        if args.mode == "show":
            result = list(tracker)

        # Второй режим: фильтрация привычек
        elif args.mode == "filter":
            pipeline = Pipeline()

            if args.status == "done":
                pipeline.add_step(filter_done(True))

            elif args.status == "not-done":
                pipeline.add_step(filter_done(False))

            if args.name:
                pipeline.add_step(filter_name(args.name))

            result = pipeline.run(list(tracker))

        # Сохраняем результат
        result_data = []

        for habit in result:
            result_data.append(habit.to_dict())

        save_data(args.output, result_data)

        logging.info("Программа успешно выполнена")
        logging.info("Количество привычек: %s", len(result))
        logging.info("Результат сохранён в: %s", args.output)

        if args.verbose:
            for habit in result:
                print(habit)

    except FileNotFoundError:
        logging.error("Ошибка: файл не найден")
        sys.exit(1)

    except json.JSONDecodeError:
        print("Ошибка: неправильный формат JSON")
        sys.exit(2)

    except (ValueError, KeyError, TypeError):
        print("Ошибка: неправильные данные в файле")
        sys.exit(3)

    except OSError:
        print("Ошибка при работе с файлом")
        sys.exit(1)


if __name__ == "__main__":
    import json
    main()
