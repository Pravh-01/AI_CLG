nums = [1,2,3,4,5,3]
sum = 0

for i in range(0, len(nums)): 
    sum = sum + nums[i]

print("Sum : " , sum)

avg = sum/len(nums)
print("Average : " , avg)