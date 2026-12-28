def Sumcube(no):
    sum = 0

    for i in range (1,no+1):
        sum = sum + (i**3)
    return sum
print(Sumcube(50000000))
#print(Sumcube(8))    