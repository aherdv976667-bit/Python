from functools import reduce
def CheckEven(No):
    return (No % 2 == 0)

def Increment(No):
    return No + 1

def Addition(a,b):
    return a + b

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data",Data)

    FData = list(filter(CheckEven,Data))
    print("Data after Filter",FData)


    MData = list(map(Increment,FData))
    print("Data after Map",MData)

    RData = reduce(Addition,MData)
    print("Data after Reduce",RData)
if __name__ == "__main__":
    main()
    