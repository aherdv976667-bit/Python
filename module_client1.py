import arithmatic   

def main():                                                 
    value1 = int(input("Enter first value : "))             
    value2 = int(input("Enter second value : "))

    Ans = arithmatic.Addition(value1, value2)                          
    print("addition is : ",Ans)

    Ans = arithmatic.Substaction(value1, value2)                       
    print("subtraction is : ",Ans)

if __name__=="__main__":               
    main()
    
