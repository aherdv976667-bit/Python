import time
import multiprocessing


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

    t1 = multiprocessing.Process(target=sumEven,args=(90000000))
    t2 = multiprocessing.Process(target=sumOdd,args=(90000000))

    t1.start()
    t2.start()

    t1.join()
    t2.join()
    end_time = time.perf_counter()

    print(f"time required : {end_time - start_time:.4f}")
    print("main thread terminated")

if __name__ =="__main__":
    main()