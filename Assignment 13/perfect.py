def Perfect(Num):
    if Num <= 1:
        return False
    result = 0
    for i in range(1, Num // 2 + 1):
        if Num % i == 0:
            result = result + i
    return result == Num

def main():
    n = int(input("Enter the Number : "))

    total = Perfect(n)
    if total:
        print("Number is Perfect.")
    else:
        print("Number is NOT Perfect.")


if __name__ == "__main__":
    main()

