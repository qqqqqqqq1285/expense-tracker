# Учёт расходов (Expense Tracker)

Простая консольная программа на Python для учёта личных расходов.
Можно добавлять расходы по категориям, смотреть список, отчёт за месяц
с процентами по категориям и следить за месячным бюджетом.

Программа запускается в Docker-контейнере на основе образа `python:3.12-slim`,
поэтому **Python на компьютере устанавливать не нужно**.
Данные сохраняются в файл `expenses.json` в папке проекта: она подключается
в контейнер как том (volume), и расходы не пропадают после удаления контейнера.

## Что нужно

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Windows / macOS)
  или Docker Engine (Linux);
- Git (или скачайте архив кнопкой **Code → Download ZIP**).

Перед запуском откройте Docker Desktop и дождитесь статуса **Engine running**.

## Как развернуть и запустить

1. Скачайте проект:

   ```
   git clone https://github.com/qqqqqqqq1285/expense-tracker.git
   cd expense-tracker
   ```

2. Запустите программу в контейнере.

   **Windows (PowerShell):**

   ```powershell
   docker run -it --rm -v "${PWD}:/app" -w /app python:3.12-slim python expenses.py
   ```

   **Windows (командная строка cmd):**

   ```bat
   docker run -it --rm -v "%cd%:/app" -w /app python:3.12-slim python expenses.py
   ```

   **Linux / macOS:**

   ```bash
   docker run -it --rm -v "$(pwd):/app" -w /app python:3.12-slim python expenses.py
   ```

   При первом запуске Docker скачает образ `python:3.12-slim` (около 50 МБ),
   следующие запуски будут мгновенными.

3. Работайте с меню:

   ```
   === Учёт расходов ===
   1) Добавить расход
   2) Список расходов
   3) Отчёт за месяц
   4) Удалить расход
   5) Бюджет на месяц
   0) Выход
   ```

4. Только отчёт за текущий месяц, без меню:

   ```powershell
   docker run --rm -v "${PWD}:/app" -w /app python:3.12-slim python expenses.py report
   ```

## Что означают параметры команды

| Параметр | Назначение |
|---|---|
| `-it` | интерактивный режим с терминалом: программа читает ввод с клавиатуры |
| `--rm` | удалить контейнер после выхода из программы |
| `-v "${PWD}:/app"` | подключить текущую папку внутрь контейнера как `/app` (том) |
| `-w /app` | сделать `/app` рабочей папкой |
| `python:3.12-slim` | образ с Python 3.12 |
| `python expenses.py` | команда, которая выполняется в контейнере |

## Где хранятся данные

Файл `expenses.json` появляется в папке проекта после первой записи:

```json
{
  "budget": 20000.0,
  "expenses": [
    {"id": 1, "date": "2026-12-01", "amount": 350.0, "category": "Продукты", "comment": "Хлеб, молоко"}
  ]
}
```

Чтобы начать учёт заново, просто удалите этот файл. Он исключён из git
(`.gitignore`), поэтому личные данные не попадут в репозиторий.

## Возможные проблемы

- `error during connect ... docker daemon` — не запущен Docker Desktop.
- `the input device is not a TTY` — уберите `-it` только у команды `report`,
  а меню запускайте из обычного окна PowerShell или терминала.
- На Windows папка проекта должна быть на диске, доступном Docker Desktop
  (по умолчанию доступны все локальные диски).
