import math


class Point:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f"Point({self.x}, {self.y})"

    def __repr__(self) -> str:
        return f"Point({self.x}, {self.y})"

    def __len__(self) -> int:
        return round(math.sqrt(self.x ** 2 + self.y ** 2))

p = Point(3, 4)
print(p)

p = Point(1, 2)
print(repr(p))

p = Point(3, 4)
print(len(p))