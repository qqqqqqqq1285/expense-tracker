# Учёт расходов (Expense Tracker)

Простая консольная программа на Python для учёта личных расходов.
Можно добавлять расходы по категориям, смотреть список, отчёт за месяц
с процентами по категориям и следить за месячным бюджетом.

Программа упакована в Docker-образ, поэтому **Python на компьютере устанавливать не нужно**.
Данные сохраняются в файл `data/expenses.json` на вашем компьютере: папка `data`
подключается в контейнер как том (volume), и расходы не пропадают после удаления контейнера.

Готовый образ опубликован в Docker Hub: **hugarden777/expense-tracker**.

## Что нужно

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Windows / macOS)
  или Docker Engine (Linux).

Перед запуском откройте Docker Desktop и дождитесь статуса **Engine running**.

## Способ 1. Готовый образ из Docker Hub (самый быстрый)

Скачивать код не нужно. Создайте любую папку, откройте в ней терминал и выполните:

**Windows (PowerShell):**

```powershell
docker run -it --rm -v "${PWD}/data:/app/data" hugarden777/expense-tracker:1.0
```

**Windows (командная строка cmd):**

```bat
docker run -it --rm -v "%cd%/data:/app/data" hugarden777/expense-tracker:1.0
```

**Linux / macOS:**

```bash
docker run -it --rm -v "$(pwd)/data:/app/data" hugarden777/expense-tracker:1.0
```

Docker сам скачает образ (около 50 МБ) при первом запуске. Рядом появится папка `data`
с файлом `expenses.json`.

## Способ 2. Собрать образ из исходного кода

```
git clone https://github.com/qqqqqqqq1285/expense-tracker.git
cd expense-tracker
docker build -t expense-tracker:1.0 .
docker run -it --rm -v "${PWD}/data:/app/data" expense-tracker:1.0
```

(в cmd вместо `${PWD}` пишите `%cd%`, в Linux/macOS — `$(pwd)`).

## Работа с программой

```
=== Учёт расходов ===
1) Добавить расход
2) Список расходов
3) Отчёт за месяц
4) Удалить расход
5) Бюджет на месяц
0) Выход
```

Только отчёт за текущий месяц, без меню — допишите в конец команды слово `report`:

```powershell
docker run --rm -v "${PWD}/data:/app/data" hugarden777/expense-tracker:1.0 report
```

## Как устроен образ (Dockerfile)

| Инструкция | Зачем |
|---|---|
| `FROM python:3.12-slim` | базовый образ: Python 3.12 без лишних пакетов |
| `WORKDIR /app` и `COPY expenses.py .` | код программы входит в образ |
| `WORKDIR /app/data` | рабочая папка для `expenses.json`, к ней подключается том |
| `ENTRYPOINT ["python", "/app/expenses.py"]` | программа запускается всегда, а слова после имени образа (например, `report`) передаются ей как аргументы |

Файл `.dockerignore` не пускает в образ личные данные (`data/`, `expenses.json`),
папку `.git` и служебные файлы.

## Параметры команды `docker run`

| Параметр | Назначение |
|---|---|
| `-it` | интерактивный режим с терминалом: программа читает ввод с клавиатуры |
| `--rm` | удалить контейнер после выхода из программы |
| `-v "${PWD}/data:/app/data"` | подключить папку `data` текущей папки внутрь контейнера (том) |
| `hugarden777/expense-tracker:1.0` | имя образа и тег версии |

## Где хранятся данные

Файл `data/expenses.json` появляется после первой записи:

```json
{
  "budget": 20000.0,
  "expenses": [
    {"id": 1, "date": "2026-12-01", "amount": 350.0, "category": "Продукты", "comment": "Хлеб, молоко"}
  ]
}
```

Чтобы начать учёт заново, удалите этот файл. Папка `data` исключена из git (`.gitignore`)
и из образа (`.dockerignore`), поэтому личные данные никуда не попадут.

## Возможные проблемы

- `error during connect ... docker daemon` — не запущен Docker Desktop.
- `the input device is not a TTY` — меню запускайте с `-it` из обычного окна PowerShell
  или терминала; для команды `report` ключ `-it` не нужен.
- В контейнере время по UTC, поэтому около полуночи «сегодняшняя» дата может отличаться
  от даты на компьютере.
