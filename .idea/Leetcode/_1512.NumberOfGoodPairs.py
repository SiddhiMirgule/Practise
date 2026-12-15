# https://leetcode.com/problems/number-of-good-pairs/description/?utm_source=chatgpt.com

nums = [1,2,3,1,1,3]

count = 0
for i in range(len(nums)):
    for j in range(len(nums)):
        if nums[i] == nums[j] and (i < j):
            count += 1
print(f"there are",count,"good pairs")
