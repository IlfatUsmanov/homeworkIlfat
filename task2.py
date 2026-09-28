first_list = [4, 1, 7, 7, 3]
length = 0
maximum = 0

for _ in set(first_list):
    length += 1  # проверяем длину

if length == 1:  # если длина = 1, то там 1 элемент, значит, нет второй величины
    print("Второго по величине элемента нет")
else:
    for number in set(first_list):  # тут проходимся по циклу и ищем максимум
        if maximum <= number:
            maximum = number

    first_list = set(first_list) - {maximum}  # превращаем в множества и вычитаем максимум
    maximum = 0 # превращаем заново в ноль для поиска максимума

    for number in set(first_list):  # тот же самый цикл
        if maximum <= number:
            maximum = number

    if not maximum:
        print("Второго по величине элемента нет")
    else:
        print(maximum)

# 2-й вариант кода

l = [0, 0] # тут и для 0 и для отрицательных подходит еще
print(max(set(l) - {max(l)})) if len(set(l)) > 1 else print("Второго по величине элемента нет")

# 3-й без max

l = [2, 1, -2, 5] # тоже для 0 и для отриц.
print(sorted(l)[len(l) - 2]) if len(set(l)) > 1 else print("Второго по величине элемента нет")
