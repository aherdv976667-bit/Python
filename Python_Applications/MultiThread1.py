#Serial Processing
def add(a,b):

    ans = a+b
    print("Addition is : ",ans)

def sub(a,b):
   
    ans= a-b
    print("Substraction is : ",ans)

def main():
    print("Main Thread Started")

    print("Addition is :")
    add(10,11)
    sub(11,10)
    print("Substraction is :")

    print("Main Thread Terminated")




if __name__=="__main__":
    main()