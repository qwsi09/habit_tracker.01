from src.habit import Habit
from src.pipeline.processor import Pipeline
from src.factories.transformers import filter_done


def test_pipeline():
    habits = [
        Habit(1, "Читать", True),
        Habit(2, "Спорт", False)
    ]

    pipeline = Pipeline()
    pipeline.add_step(filter_done(True))

    result = pipeline.run(habits)

    assert len(result) == 1
    assert result[0].name == "Читать"