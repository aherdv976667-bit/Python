def area(PI = 3.14,radius):                          # error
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