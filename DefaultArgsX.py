def area(radius,PI = 3.14):
    Result = None
    Result = PI * radius * radius
    return Result

def main():
    Ans = area(10.5)
    print(Ans)
    Ans = area(10.5,7.5)
    print(Ans)
    Ans = area (PI = 7.5,radius = 10.5)
    print(Ans)

   
if __name__ == "__main__" :
    main()