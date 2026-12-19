
def filter_done(status):
    """Фильтр выполненных привычек."""

    def check(habit):
        return habit.done == status

    return check


def filter_name(word):
    """Фильтр привычек по названию."""

    def check(habit):
        return word.lower() in habit.name.lower()

    return check


def change_name(prefix):
    """Добавление текста к названию привычки."""

    def change(habit):
        return prefix + habit.name

    return change

def filter_not_done():
    return filter_done(False)