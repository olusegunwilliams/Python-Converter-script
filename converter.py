def print_menu():
    print("\n--- Hand Unit Converter ---")
    print("1. Length (Kilometers <-> Miles)")
    print("2. Weight (Kilograms <-> Pounds)")
    print("3. Temperature (Celsius <-> Fahrenheit)")
    print("4. Exit")

def length_converter():
    print("\n1. Km to Miles")
    print("2. Miles to Km")
    choice = input("Choose (1/2): ")
    
    try:
        val = float(input("Enter value: "))
        if choice == '1':
            print(f"{val} km = {val * 0.621371:.2f} miles")
        elif choice == '2':
            print(f"{val} miles = {val / 0.621371:.2f} km")
        else:
            print("Invalid choice")
    except ValueError:
        print("Please enter a valid number.")

def weight_converter():
    print("\n1. Kg to Lbs")
    print("2. Lbs to Kg")
    choice = input("Choose (1/2): ")
    
    try:
        val = float(input("Enter value: "))
        if choice == '1':
            print(f"{val} kg = {val * 2.20462:.2f} lbs")
        elif choice == '2':
            print(f"{val} lbs = {val / 2.20462:.2f} kg")
        else:
            print("Invalid choice")
    except ValueError:
        print("Please enter a valid number.")

def temp_converter():
    print("\n1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    choice = input("Choose (1/2): ")
    
    try:
        val = float(input("Enter value: "))
        if choice == '1':
            print(f"{val}°C = {(val * 9/5) + 32:.2f}°F")
        elif choice == '2':
            print(f"{val}°F = {(val - 32) * 5/9:.2f}°C")
        else:
            print("Invalid choice")
    except ValueError:
        print("Please enter a valid number.")

def main():
    while True:
        print_menu()
        choice = input("Enter selection: ")
        
        if choice == '1':
            length_converter()
        elif choice == '2':
            weight_converter()
        elif choice == '3':
            temp_converter()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid selection, try again.")

if __name__ == "__main__":
    main()
