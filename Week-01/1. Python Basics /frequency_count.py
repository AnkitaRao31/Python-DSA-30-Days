#Method 1 Using if-else

def frequency_map(arr):
   freq_map ={}
   for i in range(len(arr)):
       if arr[i] in freq_map:
          freq_map[arr[i]] += 1
       else : 
          freq_map[arr[i]] = 1
   return freq_map


#Method 2 Using .get
def hasing_map(arr):
   hash_map ={}
   for i in range(len(arr)):
      hash_map[arr[i]] = hash_map.get(arr[i], 0) + 1

   return hash_map