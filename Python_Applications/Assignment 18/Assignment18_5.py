import MarvellousNum

def ListPrime(Numbers):
    primeSum = 0
    for num in Numbers:
        if MarvellousNum.ChkPrime(num):
            primeSum += num
    return primeSum

def main():
    n = int(input("Enter Number of Elements : "))
    Numbers = []

    print(f"Enter {n} Numbers: ", end=" ")
    Numbers = list(map(int, input().split()))
    Numbers = Numbers[:n]  

    result = ListPrime(Numbers)
    print(f"Sum of Prime Numbers: {result}")

if __name__ == "__main__":
    main()