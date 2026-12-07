class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)

    def __str__(self):
        return str(self.value)


number1 = Number(10)
number2 = Number(20)
number3 = number1 + number2

print("Sum:", number3)
