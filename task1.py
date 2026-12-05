class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def meow(self):
        return f"Мяу! Меня зовут {self.name}"

    def happy_birthday(self):
        self.age += 1

        return f"{self.name} празднует день рождения — ему {self.age}!"


cat1 = Cat("Барсик", 4)
cat2 = Cat("Пушок", 2)

print(cat1.meow())
print(cat2.meow())

print(cat1.happy_birthday())
print(cat2.happy_birthday())

print(cat1.age)
print(cat2.age)