# l2 = ["one", 'Two', 'Three', 'Four', 'Z']
l2 = ["abc", 'siuuu', 'defg', 'cdef',]

l2.sort(key = str.lower)

print(l2)
print(" slice 1 - 3 : " , l2[1:3], "\n")
print("till meet last second : " , l2[:-2] , "\n")
print("flip : " , l2[::-1] , "\n") # flip the list 
#[starting index : ending index : step]
print("1 and then every second" , l2[::2] , "\n") # first and then every second element 

l2.reverse()
print(".reverse : ", l2 , "\n")

# l3 = [1,2,4,2,3,5]

l3 = l2.copy()
l3[2] = '___'
print(l3 , "\n")

print("Length : ", len(l3) , "\n")

count = 0
for item in l3 :
    count = count + 1

print("Count : ", count , "\n")

for i in range(0, count):
    print(l3[i], end=" , ")

# if count-1 (4-1) is passed in range, then 0,1,2 [3-return]