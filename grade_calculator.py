# grade_calculator.py

def calculate_grade(marks):
    """
    This function takes marks as input
    and returns grade and message.
    """

    # Validation (Business Rule)
    if marks < 0 or marks > 100:
        return "Invalid", "Marks should be between 0 and 100"

    # Grade logic
    if marks >= 90 and marks <= 100:
        return "A+", "Outstanding performance"
    elif marks >= 80:
        return "A", "Excellent work"
    elif marks >= 70:
        return "B", "Very good"
    elif marks >= 60:
        return "C", "Good effort"
    elif marks >= 50:
        return "D", "Average"
    else:
        return "F", "Failed"


# -------- MAIN PROGRAM --------
try:
    marks = int(input("Enter your marks: "))

    grade, message = calculate_grade(marks)

    print("\n--- Result ---")
    print(f"Marks  : {marks}")
    print(f"Grade  : {grade}")
    print(f"Message: {message}")

except ValueError:
    print("❌ Please enter valid numeric marks")
