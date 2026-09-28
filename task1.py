# я не до конца понял, что можно, а что нельзя использовать, поэтому:
# 1-й вариант кода я решил без функций, параметров и т.д. типа len, sorted(reverse) (именно reverse),
# и прочее, которые мы типа не прошли на практике/лекциях
# 2-й вариант с их использованием

numbers = [1, 2, 3, 4, 5, 6, 4]
counter = 0
target = 7
pairs = set()

for x in numbers:
    counter += 1

    for y in numbers[counter:]:  # counter чтобы начать перебор с следующего элемента
        total = x + y

        if (total == target) and (x, y) not in pairs:
            # условие проверяет соотвествие таргету и отсутствие элемента в множестве
            pairs.add((x, y))

for pair in pairs:
    print(pair)
