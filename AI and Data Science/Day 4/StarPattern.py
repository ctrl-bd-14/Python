rowNo = float(input("Enter the number of rows: "))

for i in range(0, int(rowNo)):
    for j in range(0, i + 1):
        print("*", end=' ')
    print("\r")