arr = [10, 45, 23, 89, 12]

largest = arr[0]

for num in arr:
    if num > largest:
        largest = num

print("Largest element:", largest)


arr = [10, 45, 23, 89, 12]

largest = 10

45 > 10  → largest = 45
23 > 45  → False
89 > 45  → largest = 89
12 > 89  → False

Final Answer = 89