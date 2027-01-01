def Frequency(num, value):
    count = 0
    for x in num:
        if x == value:
            count += 1
    return count

def main():
    data = [  ] 
    size = int(input("Enter  Elements Count :"))

    print("Please Enter the Elements : ")
    for i in range(size):
        no = int(input())
        data.append(no)
        print( f"{data}")

    value = int(input("Enter Number to find Frequency : "))
    Answer = Frequency(data, value)
    print(f"Frequency of {value} from list is : ",Answer)

if __name__ == "__main__":
    main()