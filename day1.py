int_var = 42
float_var = 91.25
complex_var = 3 + 4j
str_var = "Akash Dharmadhikari"
bool_var = True
none_var = None

list_var = [10, 20, 30]
tuple_var = ("Python", "GenAI")
set_var = {1, 2, 3}
dict_var = {"role": "intern", "batch": 106}

variables = [
    ("int", int_var),
    ("float", float_var),
    ("complex", complex_var),
    ("str", str_var),
    ("bool", bool_var),
    ("NoneType", none_var),
    ("list", list_var),
    ("tuple", tuple_var),
    ("set", set_var),
    ("dict", dict_var),
]

for label, val in variables:
    print(f"{label:10} -> Value: {val} | Type: {type(val)}")

    # Demo 1: Multiple references & id()
a = 10
b = a
print("Demo 1:", a, b, id(a) == id(b))

# Demo 2: Reassigning a variable
a = 50
print("Demo 2 -> a:", a, "| b:", b)

# Demo 3: Mutable objects (list)
list1 = [10, 20, 30]
list2 = list1
list1.append(40)
print("Demo 3 -> list1:", list1, "| list2:", list2)

# Demo 4: Immutable objects (int)
x = 10
y = x
x = x + 5
print("Demo 4 -> x:", x, "| y:", y)
