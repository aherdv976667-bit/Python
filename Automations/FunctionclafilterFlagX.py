import sys


def main():
    if(len(sys.argv) == 1):
        print("Unableto proceed")
        print("Use --h for grtting help")
        print("Use --u for getting usage of automation script")
        return
    if(len(sys.argv) == 2):
        if(sys.argv[1]== "--h" or sys.argv[1]== "--H"):
            print("for division Enter 2 nubers seperated by space")
            print(f"Example : python {sys.argv[0]} 21 7")
            return
        elif(sys.argv[1]== "--u" or sys.argv[1]== "--U"):
            print(f"Usage : python {sys.argv[1]} 21 7")
            print("first args : any integer")
            print("second args : any integer")
        return
    else:
        print("Invalid Flag : usr either --h or --u")
    
    if (len(sys.argv) != 3):
        print("Invalid no of arguments")
        return
    print("-"*30)
    print("----------MArvellous----------")
    print("-"*30)

    no1 = int(sys.argv[1])
    
    no2 = int(sys.argv[2])

    Ans = no1 / no2
    print("Division is :",Ans)

    print("-"*41)
    print("----------------Thank you----------------")
    print("-"*41)
    
if __name__ == "__main__":
    main()