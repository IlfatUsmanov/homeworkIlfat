sales = {
    "Понедельник": [("капучино", 120, 14), ("латте", 150, 9), ("чай", 60, 21)],
    "Вторник":     [("капучино", 120, 8),  ("эспрессо", 90, 17), ("чай", 60, 12)],
    "Среда":       [("латте", 150, 11), ("эспрессо", 90, 6), ("какао", 110, 13)],
    "Четверг":     [("капучино", 120, 16), ("латте", 150, 7), ("чай", 60, 18)],
    "Пятница":     [("капучино", 120, 10), ("эспрессо", 90, 21), ("какао", 110, 9)],
}

CASES = {
    "Понедельник": "Понедельника",
    "Вторник":     "Вторника",
    "Среда":       "Среды",
    "Четверг":     "Четверга",
    "Пятница":     "Пятницы",
}


def calculate_total(day):
    total = 0
    for name, price, quantity in day:
        total += price * quantity
    return total


def find_best(day):
    best = ""
    count = 0
    for name, price, quantity in day:
        if quantity > count:
            count = quantity
            best = name
    return best


week_total = 0
max_revenue = 0
max_day = ""

for day, day_sales in sales.items():
    total = calculate_total(day_sales)
    print(day + ":", "выручка", total)

    best = find_best(day_sales)
    print("Хит " + CASES[day] + ":", best)

    week_total += total

    if total > max_revenue:
        max_revenue = total
        max_day = day

average_revenue = round(week_total / len(sales))

print("Итоговая выручка за неделю:", week_total)
print("День с максимальной выручкой:", max_day)
print("Средняя выручка за день:", average_revenue)