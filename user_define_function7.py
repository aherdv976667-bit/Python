from turtle import rt


def Addition(no1,no2):                                      #4
    result = 0
    result = no1 + no2
    return result                   #returned result from shop by shopkeeper

def Substaction(no1,no2):                                   #7
    result = 0
    result = no1 - no2
    return result   

def main():                                                 #2
    value1 = int(input("Enter first value : "))              #3 #6
    value2 = int(input("Enter second value : "))

    Ans = Addition(value1, value2)                          #5
    print("addition is : ",Ans)

    Ans = Substaction(value1, value2)                       #8
    print("subtraction is : ",Ans)

if __name__=="__main__":                #1
    main()
    
