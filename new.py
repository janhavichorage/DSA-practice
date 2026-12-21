numbers = [10, 25, 8, 45, 32, 45]

largest = numbers[0]
second_largest = None

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif num < largest:
        if second_largest is None or num > second_largest:
            second_largest = num

print("Largest element:", largest)
print("Second largest element:", second_largest)