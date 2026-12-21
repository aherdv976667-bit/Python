def Summetion(Values):
    sum = 0
    for x in Values:
        sum = sum + x
    print("Summetion is",sum)


def main():
    Data = [  ] 
    size = int(input("Enter ELement :"))

    
    print("Please Enter the Elements : ")
    for i in range(size):
        no = int(input())
        Data.append(no)
    Summetion(Data)
        
if __name__ == "__main__":
    main()