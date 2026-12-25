def Binary(Num):
    if Num == 0:
        return "0"
    result = ""
    while Num > 0:
        result = str(Num % 2) + result
        Num = Num // 2
    return result

def main():
    n = int(input("Enter the Number : "))

    total = Binary(n)
    print("Binary equivalent is", total)


if __name__ == "__main__":
    main()