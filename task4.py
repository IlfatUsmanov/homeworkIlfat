lecture = ["Аня", "Борис", "Вика", "Гоша", "Аня"]
seminar = ["Вика", "Дима", "Борис", "Ева"]

length = 0
visits = [x for x in set(lecture) | set(seminar)] # объединение: кто хотя бы куда-то пришел
both_class = [x for x in set(lecture) & set(seminar)] # пересечение: кто на обеих парах
only_lecture = [x for x in set(lecture) - set(seminar)] # разность: кто только на лекциях

for _ in visits:
    length += 1
    # из объединения и цикла находим
    # длину, т.е. количество студентов,
    # p.s.: | не может дать повторов по определению

print("Всего уникальных студентов: %s" % length)
print("На обеих парах: %s" % both_class)
print("Только на лекции: %s" % only_lecture)
print("Хотя бы на одной: %s" % visits)