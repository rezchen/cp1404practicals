"""
CP1404/CP5632 - Practical
Broken program to determine score status
"""

# TODO: Fix this!

"""
score =float(input("Enter score: "))
if score < 0 or score > 100:
    print("Invalid score")
else:
if score > 50:
print("Passable")
if score > 90:
print("Excellent")
if score < 50:
print("bad")
    
"""
MINIMUM_SCORE = 0
MAXIMUM_SCORE = 100
EXCELLENT_SCORE = 90
PASS_THRESHOLD = 50
message = ""

score = float(input("Enter score: "))

if score < MINIMUM_SCORE or score > MAXIMUM_SCORE:
    print("Invalid score")
else:
    if score >= EXCELLENT_SCORE:
        message = "Excellent"
    elif score >= PASS_THRESHOLD:
        message = "Passable"
    else:
        message = "bad"

print(message)