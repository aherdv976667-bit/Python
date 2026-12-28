import os
import multiprocessing
import time


def Sumcube(no):
    sum = 0
    print("PID is :",os.getpid())
    for i in range (1,no+1):
        sum = sum + (i**3)
    return sum

def main():
    print("PID off main process is : ",os.getpid())
    start_time = time.perf_counter()
    Data = [10000000,20000000,30000000,40000000]
    result = []
    pobj = multiprocessing.Pool()

    result  = pobj.map(Sumcube,Data)
    pobj.close()
    pobj.join()
    
    End_time = time.perf_counter()
    print(result)
    print(f"time required{End_time - start_time:.4f}")

if __name__ == "__main__":
    main()