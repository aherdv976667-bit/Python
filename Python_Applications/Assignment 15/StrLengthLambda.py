CheckLength = lambda Str: (len(Str) > 5)

def filterX(Task, Elements):
    Result = []

    for Str in Elements:
        Ret = Task(Str)

        if(Ret == True):
            Result.append(Str)

    return Result


def main():
    Size = int(input("Enter number of strings: "))
    Data = []

    for i in range(Size):
        Str = input("Enter string: ")
        Data.append(Str)

    print("Input Data:", Data)

    FData = list(filterX(CheckLength, Data))
    print("Data After Filter:", FData)


if __name__ == "__main__":
    main()


    