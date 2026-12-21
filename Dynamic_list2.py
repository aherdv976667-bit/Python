def Summetion(values):
    print("Values from Summetion Function",values)

    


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