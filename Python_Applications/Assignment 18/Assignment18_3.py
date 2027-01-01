def min(num):
    min = num[0]
    for x in num:
        if x < min:
            min = x
    return min

def main():
    data = [  ] 
    size = int(input("Enter  Elements Count :"))

    
    print("Please Enter the Elements : ")
    for i in range(size):
        no = int(input())
        data.append(no)
        print( f"{data}")

    Answer = min(data)
    print("Minimum Number from list is : ",Answer)

if __name__ == "__main__":
    main()