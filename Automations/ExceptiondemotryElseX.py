def main():
    Ans = 0
    try :
        print("Enter first Number:")
        no1 = int(input())
        print("Enter Second Number:")
        no2 = int(input())

        Ans = no1 / no2
    except ZeroDivisionError:
        print("Unable to divide by zero")   
    except ValueError :
        print("Unable to divide with non integer value")
    
    else:    
        print("Division is :",Ans)

    finally:
        print("inside finally block")

    

    
if __name__ == "__main__":
    main()