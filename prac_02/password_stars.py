# Define the minimum required password length
PASSWORD_LENGTH = 8

def main():
    """Main function to coordinate the program flow."""
    password = validate_password()
    print(len(password) * "*")

def validate_password():
    """
    Get and validate the password from the user.
    """
    password = input("Enter Password: ")
    while len(password) < PASSWORD_LENGTH:
        print(f"Invalid Password! Must be at least {PASSWORD_LENGTH} characters.")
        password = input("Enter Password: ")
    return password

# Run the main function when the script is executed
main()