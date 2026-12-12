
numbers = [2, 4, 3, 5, 7, 8, 1]
target = 9

seen = set()
pairs = []

for num in numbers:
    required = target - num

    if required in seen:
        pairs.append((required, num))

    seen.add(num)

if len(pairs) > 0:
    print("Pairs:")
    for pair in pairs:
        print(pair)
else:
    print("No pairs found")
