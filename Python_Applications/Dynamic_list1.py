
def main():
    Data = [  ] 
    size = int(input("Enter ELement :"))

    
    print("Please Enter the Elements : ")
    for i in range(size):
        no = int(input())
        Data.append(no)

    print("User Entered the Data : ",Data)
    
if __name__ == "__main__":
    main()