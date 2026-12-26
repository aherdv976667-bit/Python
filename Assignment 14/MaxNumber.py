Maxnumber = lambda no1,no2:no1 if no1>no2 else no2                


def calculation(perform, num1,num2):
    Max = perform(num1,num2)
    return Max



def main():
    no1 = int(input("Enter First number : "))
    no2 = int(input("Enter Second number : "))
    

    Ans = calculation(Maxnumber, no1 ,no2)
    print("Greater  number is a :", Ans)
    
if __name__ =="__main__" :
    main()