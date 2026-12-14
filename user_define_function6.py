def Addition(no1,no2):
    result = 0
    result = no1 + no2
    return result                   #returned result from shop by shopkeeper

def main():
    value1 = int(input("Enter first value : "))
    value2 = int(input("Enter second value : "))

    sum = Addition(value1, value2)

    print("addition is : ", sum)

if __name__=="__main__":
    main()
    
