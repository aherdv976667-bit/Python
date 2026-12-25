def Area (Length,Width):
    result = 0
    result = Length * Width
    return result

def main() :
    l  = int(input("Enter the Length : "))   
    w = int(input("Enter the Width : "))

    total = Area(l , w)
    print("Area of ractangle is",total)


if __name__ == "__main__" :
    main()

