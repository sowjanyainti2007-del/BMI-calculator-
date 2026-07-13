def get_positive_float(prompt):
    """Prompts the user for a input and ensures it is a positive number."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Error: Value must be greater than zero. Please try again.")
                continue
            return value
        except ValueError:
            print("Error: Invalid input. Please enter a valid number.")

def classify_bmi(bmi):
    """Classifies the BMI value into standard health categories."""
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25.0:
        return "Normal"
    elif 25.0 <= bmi < 30.0:
        return "Overweight"
    else:
        return "Obese"

def main():
    print("=== Body Mass Index (BMI) Calculator ===")
    
    while True:
        # 1. Prompt user for weight and height
        weight = get_positive_float("Enter your weight in kg: ")
        height = get_positive_float("Enter your height in meters: ")
        
        # 2. Calculate BMI
        bmi = weight / (height ** 2)
        
        # 3. Classify result
        category = classify_bmi(bmi)
        
        # 4. Display results rounded to 2 decimal places
        print("\n--- Results ---")
        print(f"Your BMI is: {bmi:.2f}")
        print(f"Health Category: {category}")
        print("----------------\n")
        
        # Option to run again
        again = input("Would you like to calculate another BMI? (y/n): ").strip().lower()
        if again != 'y':
            print("Thank you for using the BMI Calculator. Goodbye!")
            break

if __name__ == "__main__":
    main()
