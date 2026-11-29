
numbers = [0, 1, 0, 3, 12]

result = []

zero_count = 0

for num in numbers:

    if num != 0:
        result.append(num)
    else:
        zero_count = zero_count + 1

for i in range(zero_count):
    result.append(0)

print("Updated Array:", result)
