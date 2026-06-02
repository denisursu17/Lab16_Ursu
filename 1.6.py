class Fraction:
    def __init__(self, numerator: int, denominator: int):
        self.numerator = numerator
        self.denominator = denominator

    def __str__(self) -> str:
        return f"{self.numerator}/{self.denominator}"

    def __repr__(self) -> str:
        return f"Fraction({self.numerator}, {self.denominator})"


f = Fraction(3, 4)
print(str(f))
f = Fraction(1, 2)
print(repr(f))

f = Fraction(5, 1)
print(f) 