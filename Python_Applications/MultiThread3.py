#Parallel Processing

import threading


def add(a,b):

    ans = a+b
    print("Addition is : ",ans)

def sub(a,b):
   
    ans= a-b
    print("Substraction is : ",ans)

def main():
    print("Main Thread Started")

    t1 = threading.Thread(target=add,args=(11,10,))
    t2 = threading.Thread(target=sub,args=(11,10,))

    t1.start()
    t2.start()
    print("Main Thread Terminated")




if __name__=="__main__":
    main()