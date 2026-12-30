
Num = int(input("Enter a  number: "))
original = Num
rev = 0

while Num > 0:
    digit = Num % 10
    rev = (rev * 10) + digit
    Num = Num // 10

if original == rev:
    print("Number is Palindrome")
else:
    print("Number is not a palindrome")


Num = int (input("Enter the Number : "))

pali = Num[::-1]

print(pali)

if pali == Num: 
    print("Number is palindrome",Num)

else :
    print("Number is not Palindrome")