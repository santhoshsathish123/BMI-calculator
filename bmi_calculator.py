def check_bmi_category(bmi):
    """Categorizes the BMI value according to WHO standards."""
    if bmi < 18.5:
        return "Underweight 🟡"
    elif 18.5 <= bmi < 24.9:
        return "Normal Weight 🟢"
    elif 25 <= bmi < 29.9:
        return "Overweight 🟠"
    else:
        return "Obese 🔴"

def main():
    print("=" * 45)
    print("    OASIS INFOBYTE - TERMINAL BMI CALCULATOR    ")
    print("=" * 45)
    
    while True:
        try:
            # 1. Capture user input
            weight_input = input("\nEnter weight in kg (or type 'exit' to quit): ").strip()
            
            # Allow user to break out of the program loop safely
            if weight_input.lower() == 'exit':
                print("\nThank you for using the BMI Calculator. Goodbye!")
                break
                
            weight = float(weight_input)
            height_cm = float(input("Enter height in cm: "))
            
            # 2. Validation check
            if weight <= 0 or height_cm <= 0:
                print("⚠️  Error: Weight and height must be greater than zero.")
                continue
            
            # 3. Formula and calculation
            height_m = height_cm / 100
            bmi = round(weight / (height_m ** 2), 2)
            category = check_bmi_category(bmi)
            
            # 4. Display Results cleanly
            print("\n" + "-" * 35)
            print(f"📊  Calculated BMI : {bmi}")
            print(f"🩺  Health Category: {category}")
            print("-" * 35)
            
        except ValueError:
            print("⚠️  Error: Invalid input. Please type numbers only.")

if __name__ == "__main__":
    main()