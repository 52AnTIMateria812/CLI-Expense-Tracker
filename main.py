import argparse
import sys
from expense_manager import ExpenseManager

def create_parser():
    parser = argparse.ArgumentParser(description="CLI Трекер расходов (Expense Tracker)")
    subparsers = parser.add_subparsers(dest="command", help="Доступные команды")

    # Command: add
    add_parser = subparsers.add_parser("add", help="Добавить новый расход")
    add_parser.add_argument("--amount", type=float, required=True, help="Сумма расхода")
    add_parser.add_argument("--category", type=str, required=True, help="Категория")
    add_parser.add_argument("--description", type=str, required=True, help="Описание")

    # Command: list
    list_parser = subparsers.add_parser("list", help="Показать все расходы")
    list_parser.add_argument("--category", type=str, help="Фильтр по категории")

    # Command: remove
    remove_parser = subparsers.add_parser("remove", help="Удалить расход")
    remove_parser.add_argument("--id", type=str, required=True, help="ID расхода")

    # Command: total
    total_parser = subparsers.add_parser("total", help="Показать общую сумму")
    total_parser.add_argument("--category", type=str, help="Фильтр по категории")

    return parser

def main():
    parser = create_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    manager = ExpenseManager()

    if args.command == "add":
        expense = manager.add_expense(args.amount, args.category, args.description)
        print(f"Расход успешно добавлен! ID: {expense.id}")
    elif args.command == "list":
        expenses = manager.get_expenses(args.category)
        if not expenses:
            print("Расходы не найдены.")
        for e in expenses:
            print(f"ID: {e.id[:8]}... | Сумма: {e.amount:.2f} | Категория: {e.category} | {e.description} | {e.date}")
    elif args.command == "remove":
        manager.remove_expense(args.id)
        print("Расход успешно удален (если он существовал).")
    elif args.command == "total":
        total = manager.get_total(args.category)
        print(f"Общая сумма расходов {'(категория: ' + args.category + ')' if args.category else ''}: {total:.2f}")

if __name__ == "__main__":
    main()
