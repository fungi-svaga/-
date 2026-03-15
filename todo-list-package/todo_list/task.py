from datetime import datetime


class Task:

    PRIORITY_LEVELS = {
        'low': 1,
        'medium': 2,
        'high': 3,
        'critical': 4
    }

    def __init__(self, description: str, priority: str = 'medium', due_date: str = None):
        self.description = description
        self.priority = self._validate_priority(priority)
        self.due_date = self._validate_date(due_date) if due_date else None
        self.completed = False
        self.created_at = datetime.now()

    def _validate_priority(self, priority: str) -> str:
        if priority not in self.PRIORITY_LEVELS:
            raise ValueError(f"Приоритет должен быть одним из: {', '.join(self.PRIORITY_LEVELS.keys())}")
        return priority

    def _validate_date(self, date_str: str):
        try:
            return datetime.strptime(date_str, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("Неверный формат даты. Используйте ГГГГ-ММ-ДД")

    def mark_completed(self):
        self.completed = True

    def get_info(self) -> str:
        status = " Выполнено" if self.completed else "Не выполнено"

        priority_names = {
            'low': 'Низкий',
            'medium': 'Средний',
            'high': 'Высокий',
            'critical': 'Критический'
        }
        priority_text = priority_names.get(self.priority, 'Средний')

        date_text = f" | Срок: {self.due_date.strftime('%d.%m.%Y')}" if self.due_date else ""

        return (f"[{priority_text}] {self.description}\n"
                f"Статус: {status}{date_text}\n"
                f"Создано: {self.created_at.strftime('%d.%m.%Y %H:%M')}")

    def __str__(self):
        return self.get_info()