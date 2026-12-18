students = ["Rahul", "Amit", "Priya"]
print(students[0])  # Access
students.append("Sneha")  # Add
students[1] = "Vijay"  # Update
students.remove("Priya")  # Remove
for student in students:
    print(student)

#  Extra Topic Coverage
students.insert(1, "Kiran")
students.extend(["Neha", "Rohan"])
popped = students.pop()
print("Popped:", popped)
print("Slice:", students[1:3], "Reverse:", students[::-1])
print("Nested:", [[1, 2], [3, 4]][1][0])
squares = [n * n for n in range(1, 6)]
print("Comprehension:", squares)
students.sort()
students.reverse()
print("Sorted/Reversed:", students)
nums = [40, 10, 90, 20, 90, 50]
print("len/max/min/sum:", len(nums), max(nums), min(nums), sum(nums))

#  Logic-Building Programs (1-15)
# 1. Largest number
largest = nums[0]
for n in nums:
    if n > largest:
        largest = n
print("1. Largest:", largest)

# 2. Smallest number
smallest = nums[0]
for n in nums:
    if n < smallest:
        smallest = n
print("2. Smallest:", smallest)

# 3. Sum and average
total = sum(nums)
print("3. Sum:", total, "Avg:", total / len(nums))

# 4. Even and odd numbers
evens = [n for n in nums if n % 2 == 0]
odds = [n for n in nums if n % 2 != 0]
print("4. Evens:", evens, "Odds:", odds)

# 5. Remove duplicates (order-preserving)
unique_nums = []
for n in nums:
    if n not in unique_nums:
        unique_nums.append(n)
print("5. No duplicates:", unique_nums)

# 6. Second largest number
distinct_sorted = sorted(set(nums), reverse=True)
second_largest = distinct_sorted[1] if len(distinct_sorted) > 1 else None
print("6. Second largest:", second_largest)

# 7. Reverse without reverse()
reversed_list = nums[::-1]
print("7. Reversed:", reversed_list)

# 8. Sort without sort() (bubble sort)
arr = nums.copy()
for i in range(len(arr)):
    for j in range(0, len(arr) - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
print("8. Sorted:", arr)

# 9. Frequency of each element
freq = {}
for n in nums:
    freq[n] = freq.get(n, 0) + 1
print("9. Frequency:", freq)

# 10. Merge two lists
list_a, list_b = [1, 2, 3], [4, 5, 6]
print("10. Merged:", list_a + list_b)

# 11. Common elements between two lists
l1, l2 = [1, 2, 3, 4], [3, 4, 5, 6]
common = [x for x in l1 if x in l2]
print("11. Common:", common)

# 12. Separate positive and negative numbers
mixed = [10, -3, 0, 7, -8, 2]
pos = [x for x in mixed if x > 0]
neg = [x for x in mixed if x < 0]
print("12. Pos:", pos, "Neg:", neg)

# 13. Move all zeros to the end
zeros_arr = [0, 1, 0, 3, 12, 0]
non_zero = [x for x in zeros_arr if x != 0]
zeros_moved = non_zero + [0] * (len(zeros_arr) - len(non_zero))
print("13. Zeros at end:", zeros_moved)

# 14. Missing number in a sequence (1..n)
seq = [1, 2, 4, 5, 6]
n_seq = len(seq) + 1
missing = n_seq * (n_seq + 1) // 2 - sum(seq)
print("14. Missing:", missing)

# 15. Pairs whose sum equals target
target = 9
pairs_arr = [2, 7, 11, 15, 1, 8]
pairs = []
seen = set()
for x in pairs_arr:
    need = target - x
    if need in seen:
        pairs.append((need, x))
    seen.add(x)
print("15. Pairs summing to", target, ":", pairs)




















