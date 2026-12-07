num = int(input("Enter The Number: "))

temp = num
digits = len(str(num))
total = 0

while temp > 0:
    digit = temp % 10
    total = total + digit ** digits
    temp = temp // 10

if total == num:
    print("The Number Is Armstrong Number")
else:
    print("This is not Armstrong Number")