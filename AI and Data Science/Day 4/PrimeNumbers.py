number_examined = int(input("Enter a number to check if it is prime: "))
is_Prime = True

if number_examined > 1:
    for i in range(2, number_examined):
        if (number_examined % i) == 0:
            is_Prime = False

else:
    is_Prime = False

if is_Prime:
    print(f"{number_examined} is a prime number.")
else:
    print(f"{number_examined} is not a prime number.")