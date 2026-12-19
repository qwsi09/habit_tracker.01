
class Habit:
    """Класс одной привычки."""

    def __init__(self, habit_id, name, done=False):
        self.__id = habit_id
        self.__name = name
        self.__done = done

    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    @property
    def done(self):
        return self.__done

    def complete(self):
        """Отметить привычку выполненной."""
        self.__done = True

    def is_done(self):
        return self.__done

    def __str__(self):
        if self.__done:
            status = "Выполнено"
        else:
            status = "Не выполнено"

        return f"{self.__id}. {self.__name} - {status}"

    def __call__(self):
        """Вызов объекта отмечает привычку выполненной."""
        self.complete()

    @classmethod
    def from_dict(cls, data):
        """Создать привычку из словаря."""
        return cls(
            data["id"],
            data["name"],
            data["done"]
        )

    def to_dict(self):
        """Преобразовать привычку в словарь."""
        return {
            "id": self.__id,
            "name": self.__name,
            "done": self.__done
        }
