import MarvellousList

def main():
    Data = [  ] 
    size = int(input("Enter ELement :"))

    
    print("Please Enter the Elements : ")
    for i in range(size):
        no = int(input())
        Data.append(no)

    Answer = MarvellousList.Summetion(Data)
    print("Summetion is : ",Answer)
    
if __name__ == "__main__":
    main()