
from src.habit import Habit


class HabitTracker:
    """Класс для управления привычками."""

    def __init__(self, habits=None):
        if habits is None:
            self.__habits = []
        else:
            self.__habits = habits

    def add_habit(self, habit):
        """Добавить привычку."""
        self.__habits.append(habit)

    def delete_habit(self, habit_id):
        """Удалить привычку."""
        for habit in self.__habits:
            if habit.id == habit_id:
                self.__habits.remove(habit)
                return True

        return False

    def __len__(self):
        return len(self.__habits)

    def __str__(self):
        return f"Количество привычек: {len(self.__habits)}"

    def __iter__(self):
        return iter(self.__habits)

    @classmethod
    def from_list(cls, data):
        """Создать трекер из списка словарей."""
        habits = []

        for item in data:
            habits.append(Habit.from_dict(item))

        return cls(habits)
