Checkeven = lambda No:(No%2==0)

increment = lambda No:No + 1

Add = lambda a,b:a + b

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

#[3,5,7,9]
def reduceX(Task,Element):
    Ret = 0

    for no in Element:
        Ret = Task(Ret,no) 

    return Ret       


def main():
    Data = [1,2,3,4,5,6,7,8,9]
    print("Input Data:",Data)

    FData = list(filterX(Checkeven,Data ))
    print("Data after filter : ",FData)                     #2,4,6,8

    MData =list(mapX(increment,FData))
    print("Data After Map : ",MData)                        #3,5,7,9

    RData = reduceX(Add,MData)
    print("Data After Reduce",RData)

if __name__ == "__main__":
    main()