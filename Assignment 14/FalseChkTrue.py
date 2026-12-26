FalseChk = lambda no: False if no % 2 ==0 else True                    

def check(perform, num):
    X = perform(num)
    return X

def main():
    no= int(input("Enter First number : "))
    

    Ans = check(FalseChk, no)
    print( Ans)
    
if __name__ =="__main__" :
    main()
