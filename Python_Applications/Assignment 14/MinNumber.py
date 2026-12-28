Minnumber = lambda no1,no2:no1 if no1<no2 else no2                 

def calculation(perform, num1,num2):
    Min = perform(num1,num2)
    return Min


def main():
    no1 = int(input("Enter First number : "))
    no2 = int(input("Enter Second number : "))
    

    Ans = calculation(Minnumber, no1 ,no2)
    print("Minimun number is a :", Ans)
    
if __name__ =="__main__" :
    main()