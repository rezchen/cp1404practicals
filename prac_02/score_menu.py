#Define score-related constants
MINIMUM_SCORE = 0
MAXIMUM_SCORE = 100
EXCELLENT_THRESHOLD = 90
PASS_THRESHOLD = 50

MENU = "(G)et a valid score\n(P)rint result\n(S)how stars\n(Q)uit"


def main():
    """Displaying main menu"""
    student_score = -1

    print(MENU)
    choice = input("Enter choice: ").upper()

    while choice != "Q":
        if choice == "G":
            student_score = get_score()
        elif choice == "P":
            student_score = validate_score(student_score)
            print(get_grade(student_score))
        elif choice == "S":
            student_score = validate_score(student_score)
            display_stars(student_score)
        else:
            print("Invalid Choice")

        print(MENU)
        choice = input("Enter choice: ").upper()

    print("Farewell")

def get_score():
    """Validate score"""
    student_score = float(input("Enter score: "))
    while student_score < MINIMUM_SCORE or student_score > MAXIMUM_SCORE:
        print("Invalid score")
        student_score = float(input("Enter score: "))
    return student_score

def validate_score(student_score):
    """Validate score"""
    if student_score < MINIMUM_SCORE or student_score > MAXIMUM_SCORE:
        print("Score is invalid, please get a valid score first.")
        return get_score()
    return student_score

def get_grade(score):
    """get grade """
    if score >= EXCELLENT_THRESHOLD:
        message = "Excellent"
    elif score >= PASS_THRESHOLD:
        message = "Passable"
    else:
        message = "Bad"
    return message

def display_stars(student_score):
    """Display stars for student score"""
    print(int(student_score) * "*")

main()