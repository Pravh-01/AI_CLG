print("hello, i am here now")
l1 = ['Apple', 40, 'c', 40, 30]
print(l1)

l1[0] = 'Mango'
print(l1)

l2 = [23.0, 'Aalu', 'bc']

l1.append(l2)
l1[5][0] = 24
l1.insert(2,'Siuuu')
# l1.extend('[99, 88]') # this will add the string, one by one
l1.extend([99, 88]) # this will add the list elements
# l1.remove(40) # this will remove the first occurence of 40
#l1.pop(4) # this will remove element at index 4

# print(l1.pop()) # this will remove and return the element at index 4
# print(l1)
#l1.clear() # clear the list >> []

print(l1.index('c'))
print(l1.count(40))
#l1.sort() # must be homo only

print(l1)