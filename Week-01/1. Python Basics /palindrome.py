num = int(input())
temp = num
rev = 0
if temp == 0:
    rev = 0
else: 
    while(temp>0):
        digit = temp%10
        rev = rev * 10 + digit
        temp//=10

if num < 0:
    print("Not a Palindrome")
elif num == rev:
    print("Palindrome")
else:
    print("Not a Palindrome")

'''
Complexity
- Time Complexity: O(log10(n))
- Space Complexity: O(1)
'''
