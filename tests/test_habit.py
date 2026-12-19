from src.habit import Habit
from src.tracker import HabitTracker


def test_create_habit():
    habit = Habit(1, "Читать", False)
    assert habit.name == "Читать"


def test_complete_habit():
    habit = Habit(1, "Читать", False)
    habit.complete()
    assert habit.done is True


def test_habit_str():
    habit = Habit(1, "Читать", True)
    assert "Выполнено" in str(habit)


def test_habit_from_dict():
    data = {"id": 1, "name": "Читать", "done": False}
    habit = Habit.from_dict(data)
    assert habit.name == "Читать"


def test_tracker_add():
    tracker = HabitTracker()
    tracker.add_habit(Habit(1, "Читать"))
    assert len(tracker) == 1


def test_tracker_delete():
    tracker = HabitTracker()
    tracker.add_habit(Habit(1, "Читать"))
    assert tracker.delete_habit(1) is True


def test_tracker_delete_missing():
    tracker = HabitTracker()
    assert tracker.delete_habit(10) is False


def test_tracker_from_list():
    data = [{"id": 1, "name": "Читать", "done": False}]
    tracker = HabitTracker.from_list(data)
    assert len(tracker) == 1


def test_tracker_iteration():
    tracker = HabitTracker()
    tracker.add_habit(Habit(1, "Читать"))
    assert len(list(tracker)) == 1

def test_habit_is_done():
    habit = Habit(1, "Читать", True)
    assert habit.is_done() is True