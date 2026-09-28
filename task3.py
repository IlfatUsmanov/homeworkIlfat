words = ["кот", "пёс", "кот", "кот", "ёж", "пёс", "кот"]
count = {x: 0 for x in words}  # создаём генератором словарь "название строки": нулевое количество
values = []
place = []
temporary = -10
counter = 1

for word in words:
    count[word] += 1  # считаем кол-во элементов

for word in sorted(count):
    values.append(count[word])  # добавляем общее их кол-во

while counter <= 3:  # цикл для нахождения отсортированных элементов словаря (максимумы: 4, 2, 1)
    for element in values:
        if temporary <= element:
            temporary = element

    values = set(values) - {temporary}

    for x in count:
        if count[x] == temporary:
            place.append(temporary)

    temporary = -10 # -10, кстати, потому что у нас элементы положительные. можно -1
    counter += 1

length1 = 0
length2 = 0
length3 = 0
counter = 0

for _ in set(place): # длина множества отсорт. элементов без повторов (есть есть)
    length1 += 1

for _ in place:  # длина множества отсорт. элементов c повторами (если есть)
    length2 += 1

for _ in count:  # длина словаря, т.е. сколько ключей есть
    length3 += 1

if length1 == length2:  # проверяем, чтобы не было, например, 2 = 2
    if length3 == 0:
        print("Нулевое количество слов. Нельзя выбрать место")
    elif length3 < 3:
        print("Количество слов не соотвествует количеству мест")
    else:
        while counter < 3:
            for x in count:
                if count[x] == place[counter]:
                    pass
                    print(f"{counter + 1}. {x} — {place[counter]}")  # тут то же самое
            counter += 1
else: # по принту ясно, что мы, например, в 1 место не можем одновремен. сунуть cat = 2 и dog = 2
    print("Одинаковая частота слов. Нельзя выбрать место")

# 2-й вариант

words = ["кот", "пёс", "кот", "кот", "ёж", "пёс", "кот"]
count = {word: words.count(word) for word in words}  # кол-во через count
counter = 1

if len(count.values()) == len(set(count.values())): # проверяем, чтобы не было равных
    length = len(count)

    if length == 0:
        print("Нулевое количество слов. Нельзя выбрать место")
    elif length < 3:
        print("Количество слов не соотвествует количеству мест")
    else:
        for value in sorted(count.values(), reverse=True):
            if counter > 3:
                break

            for key in count:
                if count[key] == value:
                    print(f"{counter}. {key} — {value}")

                    counter += 1
else:
    print("Одинаковая частота слов. Нельзя выбрать место")