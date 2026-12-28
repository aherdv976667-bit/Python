def find_area(r):
    result = 3.14 * r * r
    return result

def main():
    radius = float(input("Enter radius: "))
    result = find_area(radius)
    print("Area:", result)

if __name__ == "__main__" :
    main()