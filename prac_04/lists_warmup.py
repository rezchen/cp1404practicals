"""Prac 04 — lists_warmup.py"""

numbers = [3, 1, 4, 1, 5, 9, 2]

# === WITHOUT running the code, predicted answers (手算答案)：
# numbers[0] -> 3
# numbers[-1] -> 2
# numbers[3] -> 1
# numbers[:-1] -> [3, 1, 4, 1, 5, 9]
# numbers[3:4] -> [1]
# 5 in numbers -> True
# 7 in numbers -> False
# "3" in numbers -> False
# numbers + [6, 5, 3] -> [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]

# === Now do the required statements ===
# Change the first element to the string "ten"
numbers[0] = "ten"

# Change the last element to 1
numbers[-1] = 1

# Print all the elements except the first two
print(numbers[2:])

# Print whether 9 is an element of numbers
print(9 in numbers)