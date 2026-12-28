Maxnumber = lambda no1,no2,no3:no1 if (no1>=no2 and no1>=no3) else (no2 if no2>=no3 else no3) 

        
def cal(perform, num1,num2,num3):
    Max = perform(num1,num2,num3)
    return Max


def main():
    no1 = int(input("Enter First number : "))
    no2 = int(input("Enter Second number : "))
    no3 = int(input("Enter Third number : "))
    

    Ans = cal(Maxnumber, no1 ,no2,no3)
    print("Greater  number is a :", Ans)
    
if __name__ =="__main__" :
    main()