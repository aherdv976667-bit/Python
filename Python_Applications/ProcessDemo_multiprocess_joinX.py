import multiprocessing
import os

def sumEven(no) :
    sum = 0
    print("sumEven process started with PID :",os.getpid())
    print("PID of Parent of sumEven is :",os.getppid())

def sumOdd(no) :
    sum = 0
    print("sumOdd process started with PID :",os.getpid())
    print("PID of Parent of sumOdd is :",os.getppid())
   


def main():
    print("main process started with PID :",os.getpid())
    print("PI of parent process of main process is :",os.getppid())
    

    t1 = multiprocessing.Process(target=sumEven,args=(90000000,))
    t2 = multiprocessing.Process(target=sumOdd,args=(90000000,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    
    print("main thread terminated")

if __name__ == "__main__" :
    main()