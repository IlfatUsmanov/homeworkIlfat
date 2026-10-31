STRING = ("Марс Мансурович даёт нам билет по алгебре и геометрии. Мы смотрим "
          "на билет, смотрим и понимаем, что Марс Мансурович дал нам билет сложный, очень сложный, "
          "слишком сложный. И мы понимаем: нас отчислят, точно отчислят, всех отчислят.")
ALPHABET = "".join(letter + letter.lower() for letter
                   in "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ")
separation = []

temporary = ""
for substring in STRING:
    if substring in ALPHABET:
        temporary += substring
    else:
        if temporary != "":
            separation.append(temporary.lower())
        temporary = ""

count, frequency = [], {}
lengths, maximum_length = {}, 0
for substring in separation:
    count.append(substring)

    if substring not in frequency:
        frequency[substring] = 0
    frequency[substring] += 1

    maximum_length = max(maximum_length, len(substring))

    length_substring = len(substring)
    if length_substring not in lengths:
        lengths[length_substring] = 0
    lengths[length_substring] += 1

print(f"Всего слов: {len(count)}, из них уникальных: {len(set(count))}")

top_frequency = sorted(frequency.items(), key=lambda item: (-item[1], item[0]))[:5]
print("Топ-5 самых частых слов: " + ", ".join(f"{word} ({word_count})" for word, word_count in top_frequency))

result = []
for substring in separation:
    if len(substring) == maximum_length:
        result.append(substring)
if len(result) != 1:
    print(f"Самые длинные слова: {", ".join(substring for substring in result)}")
else:
    print(f"Самое длинное слово: {result[0]}")

print(f"Слова по длинам: {lengths}")

