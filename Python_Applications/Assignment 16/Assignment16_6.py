def CheckNum(numb) :
    if numb > 0 :
        print("Number is Positive")
    elif numb < 0 :
        print("Number is Negative")

    else :
        print("Zero Number")

def main ():
    Number = int(input("ENter the Number :"))

    Dispaly = CheckNum(Number)


if __name__ == "__main__" :
    main()