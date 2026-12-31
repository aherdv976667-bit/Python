def streap(size):
    for i in range(size):
        for j in range(1, size + 1):
            print(j, end="")
        print()

def main():
    num = int(input("Enter Number  :  "))
    streap(num)

if __name__ == "__main__":
    main()
