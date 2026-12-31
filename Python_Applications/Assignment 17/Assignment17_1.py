from Assignment17_1module import *
 

def main():
    x = int(input("Enter 1st Number : "))
    y = int(input("Enter 2nd Number : "))
    result = Add(x,y)
    print("Addition is : ",result)
    result = Sub(x,y)
    print("Substraction is : ",result)
    result = Mul(x,y)
    print("Multiplication is : ",result)
    result = Div(x,y)
    print("Division is : ",result)


if __name__ == "__main__":
    main()