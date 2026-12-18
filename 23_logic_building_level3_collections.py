#  Level 3 - Collections and functions 

# Program 11: Second-largest number
def second_largest(numbers):
    unique_numbers = sorted(set(numbers))
    if len(unique_numbers) < 2:
        return None
    return unique_numbers[-2]

# Program 12: Frequency of elements
def count_frequency(numbers):
    frequency = {}
    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1
    return frequency

# Program 13: Remove duplicates (order-preserving)
def remove_duplicates(numbers):
    result = []
    for num in numbers:
        if num not in result:
            result.append(num)
    return result

# Program 14: Common elements
def common_elements(list1, list2):
    result = []
    for item in list1:
        if item in list2 and item not in result:
            result.append(item)
    return result

# Program 15: Student marks analysis
def calculate_total(marks):
    return sum(marks)

def calculate_average(marks):
    return sum(marks) / len(marks)

def find_highest(marks):
    return max(marks)

def find_lowest(marks):
    return min(marks)

values = [10, 20, 10, 30, 30, 40, 40, 50]
print("Second largest:", second_largest(values))
print("Frequency:", count_frequency([10, 20, 10, 30, 20, 10]))
print("No duplicates:", remove_duplicates([10, 20, 10, 30, 20, 40]))

a = [10, 20, 30, 40]
b = [30, 40, 50, 60]
print("Common:", common_elements(a, b))

marks = [75, 80, 85, 90, 85]
print("Total:", calculate_total(marks))
print("Average:", calculate_average(marks))
print("Highest:", find_highest(marks))
print("Lowest:", find_lowest(marks))