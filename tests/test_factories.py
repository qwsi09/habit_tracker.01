from src.habit import Habit
from src.factories.transformers import filter_done, filter_name
from src.factories.transformers import filter_not_done

def test_filter_done():
    habit = Habit(1, "Читать", True)
    check = filter_done(True)
    assert check(habit) is True


def test_filter_name():
    habit = Habit(1, "Читать книгу", False)
    check = filter_name("книгу")
    assert check(habit) is True

def test_filter_not_done():
    habit = Habit(1, "Спорт", False)
    check = filter_not_done()
    assert check(habit) is True