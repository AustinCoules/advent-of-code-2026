import numpy as np

# Part 2
result = 1
nums = np.loadtxt("input", dtype = "str")

uniqueNums, counts = np.unique(nums, return_counts=True)

topUniqueNumsIndex = np.argsort(counts)[::-1][:3]

for i in topUniqueNumsIndex:
    result = result * int(uniqueNums[i])

print(result)

# Part 2
result = 1
nums = np.loadtxt("input", dtype = "str")

uniqueNums, counts = np.unique(nums, return_counts=True)

bottomUniqueNumsIndex = np.argsort(counts)[:3]

for i in bottomUniqueNumsIndex:
    result = result * int(uniqueNums[i])

print(result)

