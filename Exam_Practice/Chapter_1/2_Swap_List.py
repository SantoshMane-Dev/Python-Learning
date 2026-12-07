numbers = list(map(int, input("Enter Numbers: ").split()))

print("\n-------- Before Swapping ------------")
print("Numbers: ", numbers)

temp = numbers[0]
numbers[0] = numbers[-1]
numbers[-1] = temp

print("\n-------- After Swapping -------------")
print("Numbers: ", numbers)