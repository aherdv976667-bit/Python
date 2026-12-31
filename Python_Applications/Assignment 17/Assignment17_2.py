def pattern(size):
    for i in range(size):
        print("*" * size)

def main():
    number = int(input("Enter the Number : "))
    pattern(number)

if __name__ == "__main__":
    main()