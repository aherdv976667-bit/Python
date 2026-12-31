def factorial(num):
    factorial = 1
    for i in range(1, num + 1):
        factorial *= i
    return factorial

def main():
    num = int(input("Enter the Number to find factorial : "))
    result = factorial(num)
    print(f"The factorial of {num} is {result}")

if __name__ == "__main__":
    main()
