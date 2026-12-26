Multiplication = lambda no1,no2:no1 * no2             

def calculation(perform, num1,num2):
    Max = perform(num1,num2)
    return Max

def main():
    no1 = int(input("Enter First number : "))
    no2 = int(input("Enter Second number : "))
    

    Ans = calculation(Multiplication, no1 ,no2)
    print("Multiplication of Entered Numbers is:", Ans)
    
if __name__ =="__main__" :
    main()