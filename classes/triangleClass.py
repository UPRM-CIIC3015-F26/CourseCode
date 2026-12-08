class Triangle:
    def __init__(self, height, base):
        self.base = base
        self.height = height
    def get_height(self):
        return self.height
    def get_base(self):
        return self.base
    def get_area(self):
        return self.base * self.height * 0.5

    def __eq__(self, other):
        return self.base == other.base and self.height == other.height

    def __str__(self):
        return f"Triangle(base={self.base}, height={self.height})"

t1 = Triangle(10, 9)
print(f"Triangle:\nbase={t1.base}\nheight={t1.get_height()}")
print(f"Triangle area: {t1.get_area()}")

t2 = Triangle(10, 9)
print(f"Triangle:\nbase={t2.base}\nheight={t2.get_height()}")
print(f"Triangle area: {t2.get_area()}")
t2.base = 90
t2.height = 86
print(f"Triangle:\nbase={t2.base}\nheight={t2.get_height()}")
print(f"Triangle area: {t2.get_area()}")

if t1.get_area() >= t2.get_area():
    print("Triangle 1 is the bigger triangle")
else:
    print("Triangle 2 is the bigger triangle")

# print(t1.sideC)

print(f"Are t1 and t2 the same instance?: {t1 is t2}")
print(f"Do t1 and t2 have the same information?: {t1 == t2}")
# t1 == t2 -> t1.__eq__(t2)

print(t1)
print(t2)