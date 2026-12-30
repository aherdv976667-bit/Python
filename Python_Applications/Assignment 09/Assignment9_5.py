def Divis(no):
    if no % 3 == 0 and  no % 5 == 0 :
        print("Number is Divisible by 3")
      
    else :
        print("Cant Divide by 3 and 5")

def main():
    num = int(input("Enter the Number Value : "))

    Divis(num)

if __name__ == "__main__":
    main()