num = int(input())

temp = abs(num)
rev = 0
if temp == 0:
    rev = 0
else: 
    while(temp>0):
        digit = temp%10
        rev = rev * 10 + digit
        temp//=10

#For negative numbers
if num < 0:       
    rev = -rev

print(rev)

''' Time: O(log10|n|)
Space: (O(1)'''
