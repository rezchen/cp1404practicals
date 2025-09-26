for i in range(1, 21, 2):
    print(i, end=' ')
print()

"""
a. count in 10s from 0 to 100: 0 10 20 30 40 50 60 70 80 90 100
"""
for i in range(1, 101, 10):
    print(i, end=' ')
print()

"""
b. count down from 20 to 1: 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1
"""
for i in range(20, 0, -1):
    print(i, end=' ')
print()

"""
c. print a number of stars.
Ask the user for a number, then print that many stars (*), all on one line.
Note:This is a very simple loop for repeating a number of times.
We use for loops for "definite" iteration like this.
while loops are used for "indefinite" iteration, like error-checking a user input.
"""

number_of_stars = int(input("Enter number of stars: "))
for i in range(number_of_stars):
    print(*, end=' ')
print()

"""
d. print lines of increasing stars.
Ask the user for a number of lines, then print lines of increasing stars, starting at 1 with no blank line.
E.g., if the user entered 4, your single loop should print:
*
**
***
****
"""
for i in range(1, number_of_stars,1):
    print('*' * i)
# print()
