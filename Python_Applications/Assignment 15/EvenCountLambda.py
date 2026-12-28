Checkeven = lambda No: (No % 2 == 0)

def filterX(Task, Elements):
    Result = []

    for No in Elements:
        Ret = Task(No)

        if(Ret == True):
            Result.append(No)

    return Result


def main():
    Size = int(input("Enter number of elements: "))
    Data = []

    for i in range(Size):
        No = int(input("Enter number: "))
        Data.append(No)

    print("Input Data:", Data)

    FData = list(filterX(Checkeven, Data))
    print("Even Numbers:", FData)

    print("Count of Even Numbers:", len(FData))


if __name__ == "__main__":
    main()
    