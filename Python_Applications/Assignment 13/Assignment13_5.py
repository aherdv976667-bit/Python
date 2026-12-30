def Grade(marks):
    result = ""
    if marks >= 75:
        result = "Distinction"
    elif marks >= 60:
        result = "First Class"
    elif marks >= 50:
        result = "Second Class"
    else :
        result = "Fail"
    return result

def main():
    m = int(input("Enter the Marks : "))

    total = Grade(m)
    print("Student is", total)


if __name__ == "__main__":
    main()