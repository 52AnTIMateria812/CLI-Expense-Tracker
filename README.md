# CLI Трекер расходов

Простая консольная утилита для учета личных расходов.

## Требования
- Python 3.9+
- Docker и Docker Compose (опционально)

## Установка и запуск

Клонируйте репозиторий и перейдите в папку проекта:

```bash
git clone https://github.com/52AnTIMateria812/CLI-Expense-Tracker.git
cd CLI-Expense-Tracker
```

## Использование

Для работы с расходами используйте файл `main.py`:

1. **Добавление расхода:**
   `python main.py add --amount 500 --category "Продукты" --description "Ужин"`

2. **Просмотр расходов:**
   `python main.py list`  
   _(можно добавить фильтр: `--category "Продукты"`)_

3. **Удаление расхода:**
   `python main.py remove --id <ID_РАСХОДА>`

4. **Просмотр суммы:**
   `python main.py total`

Данные автоматически сохраняются в файл `data.json`.
