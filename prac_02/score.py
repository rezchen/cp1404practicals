import random

#Define score-related constants
MINIMUM_SCORE = 0
MAXIMUM_SCORE = 100
EXCELLENT_SCORE = 90
PASS_THRESHOLD = 50

def main():
    """
    Main function to get the score program..
    """
    # Get score from user
    score = get_valid_score()
    result = determine_result(score)
    print(result)

    # Generate a random score and show the result
    print("\n--- Random Score Test ---")
    random_score = random.randint(MINIMUM_SCORE, MAXIMUM_SCORE)
    random_result = determine_result(random_score)
    print(f"Random Score: {random_score}")
    print(f"Result: {random_result}")

def determine_result(score):
    """
    Determine the result message based on the score.
    """
    if score >= EXCELLENT_SCORE:
        message = "Excellent"
    elif score >= PASS_THRESHOLD:
        message = "Passable"
    else:
        message = "Bad"
    return message

def get_valid_score():
    """
    Get and validate the score from the user.
    """
    score = float(input("Enter score: "))
    while score < MINIMUM_SCORE or score > MAXIMUM_SCORE:
        print("Invalid score")
        score = float(input("Enter score: "))
    return score


main()

