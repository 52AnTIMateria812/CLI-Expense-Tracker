import argparse
import sys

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

    print(f"Выбрана команда: {args.command}")

if __name__ == "__main__":
    main()
