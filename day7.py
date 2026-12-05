
arr1 = [1, 2, 3, 4, 5, 6]
arr2 = [2, 4, 6, 8, 10]

common = []
count = 0

for num in arr1:

    if num in arr2 and num not in common:
        common.append(num)
        count = count + 1

print("Common elements:", common)
print("Total common elements:", count)
