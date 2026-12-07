class ComparisonError(Exception):
    pass


number = int(input("Enter a number: "))
comparison_number = int(input("Enter the number to compare: "))

try:
    if number > comparison_number:
        raise ComparisonError("The first number is larger.")
    elif number < comparison_number:
        raise ComparisonError("The first number is smaller.")
    else:
        print("Both numbers are equal.")
except ComparisonError as error:
    print(error)
