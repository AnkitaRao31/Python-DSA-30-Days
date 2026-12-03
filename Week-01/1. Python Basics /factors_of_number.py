
#APPROACH-1 USING PRINT 
def factors(num):

    print(f"Factors of {num} are:")

    for i in range(1, num+1):
        if num%i == 0:
            print(i, end= " ") 



#APPROACH-2 USING RETURN
num = int(input())
def factors(num):

    result = []

    for i in range(1, num+1):
        if num%i == 0:
            result.append(i)

    return result

factors = f"Factors of {num} are {factors(num)}"
print(factors)


#APPROACH-3 : MOST OPTIMIZED APPROACH
def factors(num):
    for i in range(1, int(num**0.5)+1):
        if num%i == 0:
            print(i, end= " ")

            if i != num//i:
                print(num//i, end = " ")
'''
Complexity analysis
- Time Complexity: O(√n) because the loop runs only up to the square root of n.
- Auxiliary Space Complexity: O(1) because no additional data structure is used.
'''

