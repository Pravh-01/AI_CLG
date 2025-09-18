t1 = (1,[2],3,4,0) # this touple is immutable and can't be modified
#          ^
#         that element is object, is a list, even after changing the content

t1[1].append(222)
t1[1][0] = 22
# print(t1)

print(all(t1))
print(any(t1))