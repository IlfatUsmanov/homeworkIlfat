class Rectangle:
    def __init__(self, width, height):
        if min(width, height) <= 0:
            raise ValueError("Отрицательная или нулевая сторона.")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def scale(self, factor):
        if factor <= 0:
            raise ValueError("Отрицательное или нулевое масштабирование.")
        self.width *= factor
        self.height *= factor

    def __str__(self):
        return f"Прямоугольник {self.width}×{self.height}"


rect = Rectangle(5, 6)

print(rect.area())
print(rect.perimeter())

rect.scale(2)

print(rect.area())
print(rect.perimeter())

print(rect)