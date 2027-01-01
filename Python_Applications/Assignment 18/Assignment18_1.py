def sum(value):
    sum = 0
    for x in value:
        sum = sum + x
    return sum

def main():
    data = [  ] 
    size = int(input("Enter EElement :"))

    
    print("Please Enter the Elements : ")
    for i in range(size):
        no = int(input())
        data.append(no)
        print( f"{data}")

    Answer = sum(data)
    print("Sum of list is : ",Answer)

if __name__ == "__main__":
    main()