import sys


def main():
    if (len(sys.argv) != 3):
         print("Invalid no of arguments")
    return
    no1 = int(sys.argv[1])
    
    no2 = int(sys.argv[2])

    Ans = no1 / no2
    print("Division is :",Ans)

    
if __name__ == "__main__":
    main()