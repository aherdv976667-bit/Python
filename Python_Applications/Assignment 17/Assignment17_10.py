sum = lambda num: sum(int(X) for X in str(num))

def main():
    num = int(input("Enter a number: "))
    result = sum(num)
    print("Sum of digits:", result)

if __name__ == "__main__":
    main()
