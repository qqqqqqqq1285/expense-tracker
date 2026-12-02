"""Учёт личных расходов в консоли.

Расходы и месячный бюджет хранятся в файле expenses.json в рабочей папке.
При запуске в Docker эта папка подключается томом, поэтому данные
сохраняются на компьютере и не пропадают после удаления контейнера.

Запуск: python expenses.py          - меню
        python expenses.py report   - только отчёт за текущий месяц
"""
import datetime
import json
import os
import sys

DATA_FILE = "expenses.json"
CATEGORIES = ["Продукты", "Транспорт", "Кафе", "Учёба", "Связь и интернет", "Развлечения", "Другое"]
BAR_WIDTH = 24


def load():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"budget": 0, "expenses": []}


def save(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def money(value):
    return f"{value:,.2f}".replace(",", " ") + " руб."


def ask_amount(prompt):
    while True:
        text = input(prompt).strip().replace(",", ".").replace(" ", "")
        try:
            value = float(text)
            if value > 0:
                return round(value, 2)
        except ValueError:
            pass
        print("Введите положительное число, например 350 или 99,90")


def ask_date():
    while True:
        text = input("Дата (ДД.ММ.ГГГГ, Enter - сегодня): ").strip()
        if not text:
            return datetime.date.today().isoformat()
        try:
            return datetime.datetime.strptime(text, "%d.%m.%Y").date().isoformat()
        except ValueError:
            print("Неверный формат даты, пример: 01.12.2026")


def ask_category():
    for n, name in enumerate(CATEGORIES, 1):
        print(f"  {n}) {name}")
    while True:
        text = input("Категория (номер): ").strip()
        if text.isdigit() and 1 <= int(text) <= len(CATEGORIES):
            return CATEGORIES[int(text) - 1]
        print(f"Введите номер от 1 до {len(CATEGORIES)}")


def add_expense(data):
    amount = ask_amount("Сумма: ")
    category = ask_category()
    comment = input("Комментарий (необязательно): ").strip()
    date = ask_date()
    new_id = max((e["id"] for e in data["expenses"]), default=0) + 1
    data["expenses"].append({"id": new_id, "date": date, "amount": amount,
                             "category": category, "comment": comment})
    save(data)
    print(f"Расход №{new_id} сохранён: {money(amount)}, {category}")


def month_expenses(data, month=None):
    month = month or datetime.date.today().strftime("%Y-%m")
    return [e for e in data["expenses"] if e["date"].startswith(month)]


def show_list(data):
    items = sorted(data["expenses"], key=lambda e: (e["date"], e["id"]))[-15:]
    if not items:
        print("Расходов пока нет.")
        return
    print(f"\n{'№':>3}  {'Дата':10}  {'Сумма':>14}  {'Категория':16}  Комментарий")
    for e in items:
        day = datetime.date.fromisoformat(e["date"]).strftime("%d.%m.%Y")
        print(f"{e['id']:>3}  {day:10}  {money(e['amount']):>14}  {e['category']:16}  {e['comment']}")
    print(f"Показаны последние {len(items)} из {len(data['expenses'])}")


def report(data):
    today = datetime.date.today()
    items = month_expenses(data)
    print(f"\nОтчёт за {today.strftime('%m.%Y')}")
    if not items:
        print("В этом месяце расходов нет.")
        return
    total = sum(e["amount"] for e in items)
    by_cat = {}
    for e in items:
        by_cat[e["category"]] = by_cat.get(e["category"], 0) + e["amount"]
    top = max(by_cat.values())
    for cat, value in sorted(by_cat.items(), key=lambda kv: -kv[1]):
        bar = "#" * max(1, round(value / top * BAR_WIDTH))
        print(f"  {cat:16} {money(value):>14}  {value / total * 100:5.1f}%  {bar}")
    print(f"  {'Итого':16} {money(total):>14}")
    print(f"  В среднем за день: {money(total / today.day)}")
    if data["budget"]:
        left = data["budget"] - total
        state = f"осталось {money(left)}" if left >= 0 else f"ПРЕВЫШЕН на {money(-left)}"
        print(f"  Бюджет на месяц: {money(data['budget'])}, {state}")


def delete_expense(data):
    show_list(data)
    text = input("Номер расхода для удаления (Enter - отмена): ").strip()
    if not text:
        return
    found = [e for e in data["expenses"] if str(e["id"]) == text]
    if not found:
        print("Такого номера нет.")
        return
    data["expenses"].remove(found[0])
    save(data)
    print(f"Расход №{text} удалён.")


def set_budget(data):
    data["budget"] = ask_amount("Бюджет на месяц: ")
    save(data)
    print(f"Бюджет установлен: {money(data['budget'])}")


def main():
    data = load()
    if len(sys.argv) > 1 and sys.argv[1] == "report":
        report(data)
        return
    actions = {"1": add_expense, "2": show_list, "3": report, "4": delete_expense, "5": set_budget}
    while True:
        print("\n=== Учёт расходов ===")
        print("1) Добавить расход\n2) Список расходов\n3) Отчёт за месяц\n"
              "4) Удалить расход\n5) Бюджет на месяц\n0) Выход")
        choice = input("Выберите пункт: ").strip()
        if choice == "0":
            print("Данные сохранены в expenses.json. До встречи!")
            break
        if choice in actions:
            actions[choice](data)
        else:
            print("Нет такого пункта.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nВыход.")
