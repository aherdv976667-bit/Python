def Display(num ):
    for i in range(num) :
       print("*",end = "  ")


def main():
    number = int(input("Enter the Number :"))
    Display(number)

if __name__ == "__main__" :
    main()