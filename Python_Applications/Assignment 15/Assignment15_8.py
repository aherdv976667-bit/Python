Check = lambda No: (No % 3 == 0 and No % 5 == 0)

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

    FData = list(filterX(Check, Data))
    print("Data After Filter:", FData)


if __name__ == "__main__":
    main()