#!/usr/bin/python3

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from todo_list import TaskList, PriorityManager


def print_tasks(tasks, title="Список задач"):
    if not tasks:
        print(f"\n{title}: задач нет")
        return

    print(f"\n{title}:")
    for i, task in enumerate(tasks, 1):
        status = "выполнено" if task.completed else "невыполено"
        due = f" [до {task.due_date}]" if task.due_date else ""
        print(f"{i}. {status} {task.description}{due}")

def main():

    task_list = TaskList()

    task_list.add_task("Купить продукты", "high", "2026-03-01")
    task_list.add_task("Сдать курсовую", "critical", "2026-02-28")
    task_list.add_task("Позвонить маме", "medium")
    task_list.add_task("Сходить в спортзал", "low")

    while True:
        print("1. Показать все задачи")
        print("2. Добавить задачу")
        print("3. Отметить как выполненную")
        print("4. Удалить задачу")
        print("5. Фильтр по приоритету")
        print("6. Фильтр по дате")
        print("7. Сортировать задачи")
        print("8. Сводка по приоритетам")
        print("9. Детальный отчёт")
        print("10. Рекомендация следующей задачи")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == '1':
            print_tasks(task_list._tasks, "Все задачи")

        elif choice == '2':
            print("\n--- Добавление задачи ---")
            description = input("Описание задачи: ").strip()
            if not description:
                print("Ошибка: описание не может быть пустым")
                continue

            print("Приоритет (low/medium/high/critical) [medium]: ", end="")
            priority = input().strip() or "medium"

            print("Дата выполнения (ГГГГ-ММ-ДД, Enter если нет): ", end="")
            due_date = input().strip() or None

            try:
                task_list.add_task(description, priority, due_date)
                print("Задача успешно добавлена")
            except ValueError as e:
                print(f"Ошибка: {e}")

        elif choice == '3':
            pending = [t for t in task_list._tasks if not t.completed]
            print_tasks(pending, "Невыполненные задачи")
            try:
                num = int(input("Введите номер задачи для отметки: "))
                task_list.mark_completed(num)
                print("Задача отмечена как выполненная")
            except (ValueError, IndexError) as e:
                print(f"Ошибка: {e}")

        elif choice == '4':
            # Удалить задачу
            print_tasks(task_list._tasks, "Все задачи")
            try:
                num = int(input("Введите номер задачи для удаления: "))
                removed = task_list.remove_task(num)
                print(f"Задача удалена: {removed.description}")
            except (ValueError, IndexError) as e:
                print(f"Ошибка: {e}")

        elif choice == '5':
            print("Приоритет (low/medium/high/critical): ", end="")
            priority = input().strip()
            filtered = task_list.filter_by_priority(priority)
            print_tasks(filtered, f"Задачи с приоритетом'{priority}'")

        elif choice == '6':
            # Фильтр по дате
            print("Дата (ГГГГ-ММ-ДД): ", end="")
            date_str = input().strip()
            try:
                filtered = task_list.filter_by_date(date_str)
                print_tasks(filtered, f"Задачи на {date_str}")
            except ValueError as e:
                print(f"Ошибка: {e}")

        elif choice == '7':
            print("Сортировать по:")
            print("1. Приоритету")
            print("2. Дате выполнения")
            print("3. Дате создания")
            sort_choice = input("Выберите тип сортировки: ")

            if sort_choice == '1':
                task_list.sort_by_priority()
                print("Задачи отсортированы по приоритету")
            elif sort_choice == '2':
                task_list.sort_by_date()
                print("Задачи отсортированы по дате выполнения")
            elif sort_choice == '3':
                task_list.sort_by_created()
                print("Задачи отсортированы по дате создания")
            else:
                print("Неверный выбор")
                continue

            print_tasks(task_list._tasks, "Отсортированные задачи")

        elif choice == '8':
            # Сводка по приоритетам
            summary = task_list.get_summary_by_priority()
            print("\n--- СВОдка по приоритетам ---")
            print("-" * 50)

            priority_names = {
                'critical': 'Критический',
                'high': 'Высокий',
                'medium': 'Средний',
                'low': 'Низкий'
            }

            total_all = 0
            completed_all = 0

            for priority in ['critical', 'high', 'medium', 'low']:
                total = summary[priority]['total']
                completed = summary[priority]['completed']
                total_all += total
                completed_all += completed

                name = priority_names.get(priority, priority)
                if total > 0:
                    percent = (completed / total) * 100
                    print(f"{name:10} : {completed}/{total} ({percent:.0f}%)")
                else:
                    print(f"{name:10} : 0 задач")

            if total_all > 0:
                print(f"Всего     : {completed_all}/{total_all} ({(completed_all / total_all * 100):.0f}%)")

        elif choice == '9':
            print(task_list.get_detailed_report())

        elif choice == '10':
            manager = PriorityManager(task_list)
            next_task = manager.suggest_next_task()
            if next_task:
                print("\n--- Рекомендуемая задача ---")
                print(next_task.get_info())
            else:
                print("Нет задач для выполнения")

        elif choice == '0':
            print("Выход из программы")
            break

        else:
            print("Неверный ввод. Выберите пункт меню от 0 до 10.")


if __name__ == "__main__":
    main()