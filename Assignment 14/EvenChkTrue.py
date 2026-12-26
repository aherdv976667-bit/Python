EvenChk = lambda no: True if no % 2 ==0 else False            

def check(perform, num):
    X = perform(num)
    return X

def main():
    no= int(input("Enter First number : "))
    

    Ans = check(EvenChk, no)
    print( Ans)
    
if __name__ =="__main__" :
    main()