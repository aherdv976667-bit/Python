import os


def demo():
    print("PID is: ",os.getpid())

print("PID is :",os.getpid())
print("Parents PID (PPID) is :",os.getppid())