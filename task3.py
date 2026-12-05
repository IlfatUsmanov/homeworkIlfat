class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

class Line:
    def __init__(self, start, end):
        self.start = start
        self.end = end

    def __repr__(self):
        return f"Line({self.start}, {self.end})"

    def move(self, dx, dy):
        self.start.move(dx, dy)
        self.end.move(dx, dy)

    def length(self):
        return ((self.end.x - self.start.x) ** 2 + (
                self.end.y - self.start.y) ** 2) ** (1 / 2)


s = Point(0, 0)
e = Point(3, 4)
l = Line(s, e)

print(l)
print(l.length())

l.move(1, 1)
print(s)
print(l.length())