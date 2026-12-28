import time
import threading


def sumEven(no) :
    sum = 0
    print("sumeven thread started")
    for i in range(2,no,2):
        sum = sum + i
    print("Sum of Even Elements",sum)  

def sumOdd(no) :
    sum = 0
    print("sumodd thread started")
    for i in range(1,no,2):
        sum = sum + i
    print("Sum of Odd Elements",sum) 


def main():
    print("main thread started")
    start_time =time.perf_counter()

    t1 = threading.Thread(target=sumEven,args=(900,))
    t2 = threading.Thread(target=sumOdd,args=(900,))

    t1.start()
    t2.start()

    end_time = time.perf_counter()

    print(f"time required : {end_time - start_time:.4f}")
    print("main thread terminated")

if __name__ =="__main__":
    main()