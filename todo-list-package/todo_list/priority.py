from .task import Task
from .task_list import TaskList


class PriorityManager:

    def __init__(self, task_list: TaskList):
        self.task_list = task_list

    def get_priority_distribution(self) -> dict:
        distribution = {p: 0 for p in Task.PRIORITY_LEVELS.keys()}
        for task in self.task_list._tasks:
            distribution[task.priority] += 1
        return distribution

    def get_high_priority_tasks(self):
        return [task for task in self.task_list._tasks
                if task.priority in ['high', 'critical'] and not task.completed]

    def get_overdue_tasks(self):
        from datetime import date
        today = date.today()
        return [task for task in self.task_list._tasks
                if task.due_date and task.due_date < today and not task.completed]

    def suggest_next_task(self):
        pending = [task for task in self.task_list._tasks if not task.completed]
        if not pending:
            return None

        from datetime import date
        today = date.today()

        def task_score(task):
            score = Task.PRIORITY_LEVELS[task.priority] * 10

            # Просроченные задачи получают бонус
            if task.due_date:
                days_left = (task.due_date - today).days
                if days_left < 0:
                    score += 50  # Просрочено
                elif days_left == 0:
                    score += 30  # Сегодня
                elif days_left < 3:
                    score += 20  # Скоро
                elif days_left < 7:
                    score += 10  # На этой неделе

            return score

        return max(pending, key=task_score)

    def change_priority(self, task: Task, new_priority: str):
        if new_priority not in Task.PRIORITY_LEVELS:
            raise ValueError(f"Приоритет должен быть одним из: {', '.join(Task.PRIORITY_LEVELS.keys())}")
        task.priority = new_priority

    def get_statistics(self) -> dict:
        stats = {
            'total': len(self.task_list),
            'by_priority': self.get_priority_distribution(),
            'completed': sum(1 for t in self.task_list._tasks if t.completed),
            'overdue': len(self.get_overdue_tasks()),
            'high_priority': len(self.get_high_priority_tasks())
        }

        if stats['total'] > 0:
            stats['completion_rate'] = (stats['completed'] / stats['total']) * 100
        else:
            stats['completion_rate'] = 0

        return stats