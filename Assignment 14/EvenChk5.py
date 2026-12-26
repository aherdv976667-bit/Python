EvenChk = lambda no: True if no % 5 ==0 else False            

def check(perform, num):
    Max = perform(num)
    return Max

def main():
    no= int(input("Enter First number : "))
    

    Ans = check(EvenChk, no)
    print( Ans)
    
if __name__ =="__main__" :
    main()