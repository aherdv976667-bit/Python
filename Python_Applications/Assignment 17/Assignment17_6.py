def pattern(rows):
    for i in range(rows, 0, -1):
        print("*" * i)

def main():
    num = int(input("Enter Number  :  "))
    pattern(num)

if __name__ == "__main__":
    main()
