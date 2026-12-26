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