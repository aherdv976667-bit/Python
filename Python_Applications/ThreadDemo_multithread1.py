import time


def sumEven(no) :
    sum = 0
    for i in range(2,no,2):
        sum = sum + i
    print("Sum of Even Elements",sum)  

def sumOdd(no) :
    sum = 0
    for i in range(1,no,2):
        sum = sum + i
    print("Sum of Odd Elements",sum) 


def main():
    start_time =time.perf_counter()
    sumEven(900000000)
    sumOdd(900000000)
    End_time = time.perf_counter()

    print(f"time required : {End_time - start_time :.4f}")

if __name__ =="__main__":
    main()