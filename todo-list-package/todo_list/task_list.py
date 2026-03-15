from .task import Task
from datetime import datetime


class TaskList:

    def __init__(self):
        self._tasks = []

    def add_task(self, description: str, priority: str = 'medium', due_date: str = None) -> Task:
        task = Task(description, priority, due_date)
        self._tasks.append(task)
        return task

    def remove_task(self, index: int) -> Task:
        if 1 <= index <= len(self._tasks):
            return self._tasks.pop(index - 1)
        raise IndexError("Задача с таким номером не найдена")

    def mark_completed(self, index: int) -> bool:
        if 1 <= index <= len(self._tasks):
            self._tasks[index - 1].mark_completed()
            return True
        raise IndexError("Задача с таким номером не найдена")

    def find_by_description(self, search_text: str):
        search_text = search_text.lower()
        return [task for task in self._tasks
                if search_text in task.description.lower()]

    def filter_by_priority(self, priority: str):
        return [task for task in self._tasks if task.priority == priority]

    def filter_by_date(self, date_str: str):
        try:
            filter_date = datetime.strptime(date_str, "%Y-%m-%d").date()
            return [task for task in self._tasks
                    if task.due_date and task.due_date == filter_date]
        except ValueError:
            raise ValueError("Неверный формат даты. Используйте ГГГГ-ММ-ДД")

    def get_summary_by_priority(self) -> dict:
        summary = {
            'low': {'total': 0, 'completed': 0},
            'medium': {'total': 0, 'completed': 0},
            'high': {'total': 0, 'completed': 0},
            'critical': {'total': 0, 'completed': 0}
        }

        for task in self._tasks:
            summary[task.priority]['total'] += 1
            if task.completed:
                summary[task.priority]['completed'] += 1

        return summary

    def get_detailed_report(self) -> str:
        if not self._tasks:
            return "Список задач пуст."

        lines = []
        lines.append("Детальный отчёт по задачам")

        for i, task in enumerate(self._tasks, 1):
            lines.append(f"\nЗадача №{i}")
            lines.append(task.get_info())

        # Статистика
        total = len(self._tasks)
        completed = sum(1 for t in self._tasks if t.completed)
        pending = total - completed

        lines.append("Статистика")
        lines.append(f"Всего задач: {total}")
        lines.append(f"Выполнено: {completed}")
        lines.append(f"Осталось: {pending}")
        lines.append(f"Процент выполнения: {(completed / total * 100):.1f}%" if total > 0 else "0%")

        return "\n".join(lines)

    def sort_by_priority(self, reverse: bool = False):
        self._tasks.sort(
            key=lambda t: (Task.PRIORITY_LEVELS[t.priority], t.due_date or datetime.max),
            reverse=reverse
        )

    def sort_by_date(self, reverse: bool = False):
        self._tasks.sort(
            key=lambda t: (t.due_date or datetime.max, Task.PRIORITY_LEVELS[t.priority]),
            reverse=reverse
        )

    def sort_by_created(self, reverse: bool = False):
        self._tasks.sort(key=lambda t: t.created_at, reverse=reverse)

    def __len__(self):
        return len(self._tasks)

    def __getitem__(self, index):
        return self._tasks[index]