# Трекер привычек

## Описание проекта

Трекер привычек — это простая программа на Python для работы со списком привычек.

Программа позволяет:
- просматривать список привычек;
- фильтровать привычки по статусу выполнения;
- искать привычки по названию;
- сохранять результат в JSON-файл;
- записывать информацию о работе программы в лог.

## Структура данных

Каждая привычка хранится в виде словаря с тремя полями:

- `id` — номер привычки;
- `name` — название привычки;
- `done` — статус выполнения (`true` или `false`).

Пример:

```json
[
    {
        "id": 1,
        "name": "Читать книгу",
        "done": false
    },
    {
        "id": 2,
        "name": "Заниматься спортом",
        "done": true
    }
]
```

## Структура проекта

```text
habit_tracker/
│
├── main.py
├── data/
│   └── input.json
│
├── src/
│   ├── habit.py
│   ├── tracker.py
│   ├── file_manager.py
│   ├── logger.py
│   ├── factories/
│   │   └── transformers.py
│   ├── decorators/
│   │   └── tools.py
│   └── pipeline/
│       └── processor.py
│
├── tests/
│   ├── test_habit.py
│   ├── test_factories.py
│   └── test_pipeline.py
│
└── .gitignore
```

## Запуск программы

Для запуска нужно открыть терминал в папке проекта и выполнить команду:

```bash
python main.py --input data/input.json --output data/output.json --mode show
```

## Режимы работы

### 1. Просмотр привычек

```bash
python main.py --input data/input.json --output data/output.json --mode show
```

Программа загружает привычки и сохраняет их в выходной файл.

### 2. Фильтрация выполненных привычек

```bash
python main.py --input data/input.json --output data/output.json --mode filter --status done
```

### 3. Фильтрация невыполненных привычек

```bash
python main.py --input data/input.json --output data/output.json --mode filter --status not-done
```

### 4. Поиск по названию

```bash
python main.py --input data/input.json --output data/output.json --mode filter --name книга
```

## Дополнительные параметры

- `--input` — путь к входному JSON-файлу;
- `--output` — путь к выходному JSON-файлу;
- `--mode` — режим работы программы: `show` или `filter`;
- `--status` — статус привычек: `done`, `not-done` или `all`;
- `--name` — поиск привычки по названию;
- `--verbose` — подробный вывод информации о работе программы;
- `--help` — показать справку по командам.

## Тестирование

Для запуска тестов используется команда:

```bash
python -m pytest
```

Для проверки покрытия кода тестами:

```bash
python -m pytest --cov=src
```

## Логирование

Программа записывает сообщения о своей работе в файл `app.log`.

Для более подробного вывода можно использовать параметр `--verbose`.

## Итог

В результате получилась простая программа для хранения и фильтрации привычек с использованием классов, функций, декораторов, конвейера обработки данных, JSON-файлов и логирования.