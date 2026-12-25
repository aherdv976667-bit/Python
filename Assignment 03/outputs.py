#lst = [10,20,30]
#tpl = (10,20,30)

#lst[0] = 100
#tpl[0] = 100

#import keyword
#print(keyword.kwlist)      # Standard reserved keywords
#print(keyword.softkwlist)

string = "Darshan"
string2 = "Aher"
print(string,string2)

s = "python"
print(id(s))
s = s + "3"
print(s)
print(id(s))
s = 3
print(id(s))


d = {1 : "One", 1 : "ONE", 2 : "TWO"}
print(d)


r = range(5)
print(r)
print(list(r))

R = range(1,10)
S = range(1,10,2)
print(list(R),list(S))

b = bytes([65,66,67])
print(b)
print(type(b))

b = bytes([65,66,67])
print(b)


ba = bytearray([65,66,67])
ba [0] = 97
print(ba)


c = None
print (type(c))
print(c == False)

print(None == 0)
print(None == "")
print(None == False)

num = {100,200,300,500}
city = {"pune","Mumbai","Delhi"}
num.add(400)
city.add("Vizac")
num.remove(100)
print(num)
print(city)

yy = {10,20,30,10,20}
print(yy)
