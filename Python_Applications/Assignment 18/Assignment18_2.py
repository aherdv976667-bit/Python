def max(value):
    max = 0
    for x in value:
        if x > max:
            max = x
    return max

def main():
    data = [  ] 
    size = int(input("Enter  Elements Count :"))

    
    print("Please Enter the Elements : ")
    for i in range(size):
        no = int(input())
        data.append(no)
        print( f"{data}")

    Answer = max(data)
    print("Maximum Number from list is : ",Answer)

if __name__ == "__main__":
    main()