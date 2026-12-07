
rows = int(input("Enter Number Of Rows: "))
cols = int(input("Enter Number Of Columns: "))


matrix1 = []

for i in range(rows):
    while True:
        row = list(map(int, input("Enter Elements: ").split()))

        if len(row) == cols:
            matrix1.append(row)
            break
        else:
            print("Enter exactly", cols, "elements.")


matrix2 = []

for i in range(rows):
    while True:
        row = list(map(int, input("Enter Elements: ").split()))

        if len(row) == cols:
            matrix2.append(row)
            break
        else:
            print("Enter exactly", cols, "elements.")

# Matrix Addition
result = []

for i in range(rows):
    row = []

    for j in range(cols):
        value = matrix1[i][j] + matrix2[i][j]
        row.append(value)

    result.append(row)

print("Result:")

for row in result:
    print(row)
