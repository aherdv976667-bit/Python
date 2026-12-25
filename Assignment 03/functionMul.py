#Fuction with Parameter

def Multiplication(v1, v2):
    return v1 * v2
    return Multiplication

def main():
    A = int(input("Enter the first Number : "))

    B = int(input("Enter the second Number : "))

    Ans =Multiplication(A,B)
    print("Multiplication of Accepted Numbers is : ", Ans)

if __name__ == "__main__":
    main()
