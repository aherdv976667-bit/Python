def area(radius = 10.5,PI = 3.14):                          # error
    Result = None
    Result = PI * radius * radius
    return Result

def main():
    Ans = area()
    print(Ans)
    Ans = area(20.5)
    print(Ans)
    Ans = area(20.5,7.5)
    print(Ans)
    Ans = area (PI = 7.5,radius = 20.5)
    print(Ans)

   
if __name__ == "__main__" :
    main()                                                  #important for Arguments knows