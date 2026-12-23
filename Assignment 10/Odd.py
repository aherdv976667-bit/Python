def EvenChk(n) :
    for i in range(1,n + 1):
        if i % 2 ==1:
            print(i,end =",")
        
  
num = int(input("Enter the number"))

EvenChk(num)