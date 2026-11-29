
numbers = [0, 5, 0, 3, 8, 0, 2]

position = 0

for i in range(len(numbers)):

    if numbers[i] != 0:

        temp = numbers[position]
        numbers[position] = numbers[i]
        numbers[i] = temp

        position = position + 1

print("Updated Array:", numbers)
