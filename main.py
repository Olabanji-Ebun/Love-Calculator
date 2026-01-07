def calculate_love_score(name1, name2):
    """
    Calculates a love score based on the occurrence of letters in 'TRUE LOVE'.
    Returns the score (int) and the result message (str).
    """
    combined_names = (name1 + name2).lower()

    # Count occurrences of T, R, U, E
    t = combined_names.count("t")
    r = combined_names.count("r")
    u = combined_names.count("u")
    e = combined_names.count("e")
    first_digit = t + r + u + e

    # Count occurrences of L, O, V, E
    l = combined_names.count("l")
    o = combined_names.count("o")
    v = combined_names.count("v")
    e = combined_names.count("e")
    second_digit = l + o + v + e

    # Combine digits to form the score
    score = int(f"{first_digit}{second_digit}")

    if score < 10 or score > 90:
        message = f"Your score is {score}, you go together like coke and mentos."
    elif 40 <= score <= 50:
        message = f"Your score is {score}, you are alright together."
    else:
        message = f"Your score is {score}."

    return score, message

def main():
    print("Welcome to the Love Calculator!")

    while True:
        print("\n--- New Calculation ---")
        name1 = input("Enter your name: ")
        name2 = input("Enter their name: ")

        if not name1 or not name2:
            print("Error: Please enter both names.")
            continue

        print("The Love Calculator is calculating your score...")
        _, message = calculate_love_score(name1, name2)
        print(message)

        again = input("\nDo you want to calculate again? (yes/no): ").strip().lower()
        if again not in ['yes', 'y']:
            print("Goodbye! May you find true love.")
            break

if __name__ == "__main__":
    main()
