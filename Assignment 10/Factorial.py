num = int(input("Enter the number for Factorial find : "))

def fact(n) :
    result = 1
    for i in range(1,n + 1):
        result *= i
    return result

Ans = fact(num)
print("Factorial of the number are",Ans)


