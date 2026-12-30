def Addition(no1,no2):                                   
    result = 0
    result = no1 + no2
    return result   


def Substaction(no1,no2):                                 
    result = 0
    result = no1 - no2
    return result 

def Multiplication(no1,no2):
    result = 0
    result = no1 * no2 
    return result

def Division(no1,no2):
    result = 0
    result = no1 / no2
    return result


def main():                                                
    value1 = int(input("Enter first value : "))             
    value2 = int(input("Enter second value : "))


    Ans = Addition(value1, value2)                        
    print("addition is : ",Ans)

    Ans = Substaction(value1, value2)                       
    print("subtraction is : ",Ans)

    Ans = Multiplication(value1, value2)                       
    print("Multiplication is : ",Ans)

    Ans = Division(value1, value2)                       
    print("Division is : ",Ans)

if __name__=="__main__":                
    main()