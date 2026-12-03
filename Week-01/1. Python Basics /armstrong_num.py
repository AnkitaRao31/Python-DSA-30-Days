num = int(input())
total = 0
temp = num
power = 0

# the number of digits without converting the integer into a string
if num == 0:
    power = 1
else: 
    while temp>0:
        power +=1
        temp//=10
#------------------------------------------------------------------      

temp = num

while temp>0:
    digit = temp%10
    total += digit ** power
    temp//=10

if num < 0 :
    print("Not an Armstrong")

elif total == num:
    print("Armstrong")
else:
    print("Not an Armstrong")


''' 
Complexity:
- Time: O(log10(n))
- Space: (O(1)
'''


# ----------- OPTIMISED WAY--------------
def armstrong(num):

    if num < 0:
        return False
        
    total = 0
    nod = len(str(num))
    temp = num
    while temp>0:
        digit = temp%10
        total += digit ** nod
        temp//=10
    
    return total == num
#-----------------------------------------



