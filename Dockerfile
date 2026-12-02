# Учёт расходов: консольная программа на Python
FROM python:3.12-slim

# Код программы лежит в /app и входит в образ
WORKDIR /app
COPY expenses.py .

# Рабочая папка для expenses.json: к ней подключается том,
# поэтому расходы сохраняются на компьютере между запусками
WORKDIR /app/data

# Порт не нужен: программа консольная.
# ENTRYPOINT фиксирует программу, а аргументы из docker run
# передаются ей: "docker run ... образ report" покажет только отчёт
ENTRYPOINT ["python", "/app/expenses.py"]
