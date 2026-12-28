Square = lambda No: No * No

def mapX(Task, Element):
    Result = []

    for No in Element:
        Ret = Task(No)
        Result.append(Ret)

    return Result
    


def main():
    Size = int(input("Enter number of elements: "))
    Data = []

    for i in range(Size):
        No = int(input("Enter number: "))
        Data.append(No)

    print("Input Data:", Data)

    MData = list(mapX(Square, Data))
    print("Data After Map:", MData)


if __name__ == "__main__":
    main()