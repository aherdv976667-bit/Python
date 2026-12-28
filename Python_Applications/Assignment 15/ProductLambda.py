Multiply = lambda a,b: a * b

def reduceX(Task, Element):
    Ret = Element[0]

    for No in Element[1:]:
        Ret = Task(Ret, No)

    return Ret


def main():
    Size = int(input("Enter number of elements: "))
    Data = []

    for i in range(Size):
        No = int(input("Enter number: "))
        Data.append(No)

    print("Input Data:", Data)

    RData = reduceX(Multiply, Data)
    print("Product of All Elements:", RData)


if __name__ == "__main__":
    main()