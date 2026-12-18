a = {10, 20, 30, 40}
b = {30, 40, 50, 60}
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b))

#  Extra Topic Coverage
s = {1, 2, 2, 3}
s.add(4)
s.update([5, 6])
s.discard(99)  # Safe remove
s.remove(1)
popped = s.pop()
print("s:", s, "popped:", popped)
print("Subset/Superset:", {10, 20}.issubset(a), a.issuperset({10, 20}))
set_comp = {x * x for x in range(1, 6)}
print("Set comprehension:", set_comp)

#  Logic-Building Programs (1-9)
l1, l2 = [1, 2, 2, 3], [2, 3, 4]
print("1. Deduplicated list:", list(set(l1)))
print("2. Common elements:", list(set(l1) & set(l2)))
print("3. Unique elements:", list(set(l1) ^ set(l2)))
print("4. In first not second:", list(set(l1) - set(l2)))
print("5. Is subset:", {2, 3}.issubset(set(l1)))

course_a = {"Amit", "Priya", "Rahul"}
course_b = {"Priya", "Sneha", "Amit"}
print("6. Either course:", course_a | course_b)
print("7. Both courses:", course_a & course_b)
print("8. Unique chars in 'banana':", set("banana"))
print("9. Same unique chars:", set("listen") == set("silent"))