"""
Password Strength Checker
Author: Vedeash Mahendiran
Course: MSIT 3000 - Lab 05
Description:
    This script checks the strength of a password entered by the user.
    It evaluates length, use of numbers, and special characters to
    determine if the password is Weak, Medium, or Strong. It also
    gives the user tips on how to improve their password.
"""

# Data structure 1 - list of accepted special characters
special_chars = ["!", "@", "#", "$", "%", "&", "*", "^", "-", "_"]

# Data structure 2 - dictionary mapping strength level to advice
strength_tips = {
    "Weak":   "Use at least 8 characters, a number, and a special character.",
    "Medium": "Add a number and a special character to make it stronger.",
    "Strong": "Great password! Make sure you store it safely."
}

def analyze_password(password):
    """Analyze password and return a dict of properties."""
    has_number  = False
    has_special = False

    # Loop through each character to check its type
    for char in password:
        if char.isdigit():          # Conditional - check for digit
            has_number = True
        if char in special_chars:   # Conditional - check for special char
            has_special = True

    return {
        "length"     : len(password),
        "has_number" : has_number,
        "has_special": has_special
    }


def get_strength(analysis):
    """Return strength level based on analysis results."""
    if analysis["length"] >= 8 and analysis["has_number"] and analysis["has_special"]:
        return "Strong"
    elif analysis["length"] >= 6:
        return "Medium"
    else:
        return "Weak"


def display_result(password, analysis, strength):
    """Printing a formatted result summary."""
    print("\n" + "=" * 40)
    print("     PASSWORD STRENGTH REPORT")
    print("=" * 40)
    print(f"  Password Length : {analysis['length']} characters")
    print(f"  Contains Number : {'Yes' if analysis['has_number'] else 'No'}")
    print(f"  Contains Special: {'Yes' if analysis['has_special'] else 'No'}")
    print(f"  Strength Level  : {strength}")
    print(f"  Tip             : {strength_tips[strength]}")
    print("=" * 40 + "\n")


def main():
    """Main entry point which handles input and runs the checker."""
    print("\n=== Password Strength Checker ===")

    # Input with validation
    while True:
        user_password = input("Enter a password to check (or 'quit' to exit): ").strip()

        # Conditional - handle blank input
        if not user_password:
            print("  Please enter a password.")
            continue

        if user_password.lower() == "quit":
            print("Goodbye!")
            break

        # Run the three-step check
        analysis = analyze_password(user_password)
        strength = get_strength(analysis)
        display_result(user_password, analysis, strength)


# Entry point
if __name__ == "__main__":
    main()