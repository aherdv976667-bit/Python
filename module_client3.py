from arithmatic import Addition,Substaction
def main():                                                 
    value1 = int(input("Enter first value : "))             
    value2 = int(input("Enter second value : "))

    Ans = Addition(value1, value2)                          
    print("addition is : ",Ans)

    Ans = Substaction(value1, value2)                       
    print("subtraction is : ",Ans)

if __name__=="__main__":               
    main()
    
