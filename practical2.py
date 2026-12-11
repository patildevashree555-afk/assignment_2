"""
Practical 2: Data Types, Operators and Mutability
Subject: Python Programming

This practical demonstrates:
1. Python built-in data types
2. Arithmetic, comparison, logical, assignment, membership and identity operators
3. Mutable and immutable objects
"""

print("=" * 60)
print("PRACTICAL 2: DATA TYPES, OPERATORS AND MUTABILITY")
print("=" * 60)

# ------------------------------------------------------------
# 1. DATA TYPES
# ------------------------------------------------------------
print("\n1. PYTHON DATA TYPES")

integer_value = 25
float_value = 12.5
complex_value = 3 + 4j
string_value = "Python Programming"
boolean_value = True
list_value = [10, 20, 30]
tuple_value = (10, 20, 30)
set_value = {10, 20, 30}
dictionary_value = {"name": "Aarav", "age": 20}
none_value = None

values = [
    ("Integer", integer_value),
    ("Float", float_value),
    ("Complex", complex_value),
    ("String", string_value),
    ("Boolean", boolean_value),
    ("List", list_value),
    ("Tuple", tuple_value),
    ("Set", set_value),
    ("Dictionary", dictionary_value),
    ("NoneType", none_value),
]

for label, value in values:
    print(f"{label}: {value!r} | Type: {type(value).__name__}")


# ------------------------------------------------------------
# 2. OPERATORS
# ------------------------------------------------------------
print("\n2. PYTHON OPERATORS")

a = 15
b = 4

print("\nArithmetic Operators")
print("Addition (+):", a + b)
print("Subtraction (-):", a - b)
print("Multiplication (*):", a * b)
print("Division (/):", a / b)
print("Floor Division (//):", a // b)
print("Modulus (%):", a % b)
print("Exponent (**):", a ** b)

print("\nComparison Operators")
print("Equal to (==):", a == b)
print("Not equal to (!=):", a != b)
print("Greater than (>):", a > b)
print("Less than (<):", a < b)
print("Greater than or equal to (>=):", a >= b)
print("Less than or equal to (<=):", a <= b)

print("\nLogical Operators")
x = True
y = False
print("AND:", x and y)
print("OR:", x or y)
print("NOT:", not x)

print("\nAssignment Operators")
number = 10
number += 5
print("After += 5:", number)
number -= 3
print("After -= 3:", number)
number *= 2
print("After *= 2:", number)
number //= 4
print("After //= 4:", number)

print("\nMembership Operators")
fruits = ["apple", "banana", "mango"]
print("'apple' in fruits:", "apple" in fruits)
print("'orange' not in fruits:", "orange" not in fruits)

print("\nIdentity Operators")
first_list = [1, 2, 3]
second_list = first_list
third_list = [1, 2, 3]
print("first_list is second_list:", first_list is second_list)
print("first_list is third_list:", first_list is third_list)
print("first_list == third_list:", first_list == third_list)


# ------------------------------------------------------------
# 3. MUTABILITY
# ------------------------------------------------------------
print("\n3. MUTABILITY")

# Mutable example: list can be changed after creation.
my_list = [10, 20, 30]
print("Original list:", my_list)
my_list[0] = 100
my_list.append(40)
print("Modified list:", my_list)

# Immutable example: tuple cannot be changed after creation.
my_tuple = (10, 20, 30)
print("\nOriginal tuple:", my_tuple)
try:
    my_tuple[0] = 100
except TypeError as error:
    print("Tuple modification error:", error)

# Strings are also immutable.
my_string = "Python"
print("\nOriginal string:", my_string)
try:
    my_string[0] = "J"
except TypeError as error:
    print("String modification error:", error)

# Dictionary is mutable.
student = {"name": "Aarav", "course": "BCA"}
print("\nOriginal dictionary:", student)
student["course"] = "BSc IT"
student["city"] = "Panvel"
print("Modified dictionary:", student)

print("\nConclusion:")
print("Python supports different built-in data types and operators.")
print("Lists and dictionaries are mutable, while tuples and strings are immutable.")
print("\nPractical 2 completed successfully.")
