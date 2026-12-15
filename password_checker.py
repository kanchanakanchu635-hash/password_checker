def check_password_strength(password):
    special_chars = "!@#$%^&*()-_=+[]{}|;:',.<>?/"
    feedback = []

    if len(password) < 8:
        feedback.append("Make it at least 8 characters long.")
    if not any(char.isupper() for char in password):
        feedback.append("Add at least one uppercase letter.")
    if not any(char.islower() for char in password):
        feedback.append("Add at least one lowercase letter.")
    if not any(char.isdigit() for char in password):
        feedback.append("Include at least one number.")
    if not any(char in special_chars for char in password):
        feedback.append("Include at least one special character (e.g., !, @, #).")

    if not feedback:
        print("Result: Strong Password!")
    else:
        print("Result: Weak Password. To improve it:")
        for tip in feedback:
            print(f"- {tip}")


if __name__ == "__main__":
    user_pwd = input("Enter a password to test: ")
    check_password_strength(user_pwd)
