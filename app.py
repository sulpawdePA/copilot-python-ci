# add functions here
def add(a, b):
    return a + b

# add main function to run the app
if __name__ == "__main__":
    print("Welcome to the app!")
    x = int(input("Enter first number: "))
    y = int(input("Enter second number: "))
    result = add(x, y)
    print(f"The sum of {x} and {y} is: {result}")   