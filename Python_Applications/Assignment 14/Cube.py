Squareroot = lambda no:no*no*no                 #real logic( no ** 3 )


def calculation(X,no):
    root = X(no)
    return root



def main():
    no = int(input("Enter the number : "))
    print("Input Data:",no)

    Ans = calculation(Squareroot, no)
    print("Square of number :", Ans)
    
if __name__ =="__main__" :
    main()