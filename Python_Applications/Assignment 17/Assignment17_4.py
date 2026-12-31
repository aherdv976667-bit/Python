sumfactors = lambda num: sum(i for i in range(1, num) if num % i == 0)


def main():
    num = int(input("Enter a number: "))
    result = sumfactors(num)
    print(f"The sum of factors of {num} is {result}")

if __name__ == "__main__":
    main()



#def sumfactors(num):
#   for i in range(1, num):
#           total += i
#   return total
