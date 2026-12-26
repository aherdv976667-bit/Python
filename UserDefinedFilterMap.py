def Checkeven(No):
    return(No%2==0)

def increment(No):
    No + 1

def filterX(Task,Elements):
    Result = []

    for No in Elements:
        Ret = Task(No)

        if(Ret == True):
            Result.append(No)
    return Result     

def mapX (Task,Element) :
    Result =[]
    for no in Element:
        Ret = Task(no)
        Result.append(Ret)
    return Result
def main():
    Data = [1,2,3,4,5 ,6]
    print("Input Data:",Data)

    FData = list(filterX(Checkeven,Data ))
    print("Data after filter : ",FData)

    MData =list(mapX(increment,FData))
    print("Data After Map : ",MData)

if __name__ == "__main__":
    main()