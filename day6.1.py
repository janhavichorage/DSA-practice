
numbers = [10, 20, 30, 10, 40, 20, 50, 30]

visited = []
duplicates = []

for num in numbers:

    if num not in visited:
        visited.append(num)

    elif num not in duplicates:
        duplicates.append(num)

print("Duplicate elements:", duplicates)
