try:
    age = int(input("Enter your age: "))

    if age % 2 == 0:
        print("The age is EVEN")
    else:
        print("The age is ODD")

except ValueError:
    print("Value Error: Please enter a valid integer age only")
