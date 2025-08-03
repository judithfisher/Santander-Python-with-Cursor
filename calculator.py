def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

def check_user_choice(user_choice):
    if user_choice == "add" or user_choice == "1":
        return True
    elif user_choice == "subtract" or user_choice == "2":
        return True
    elif user_choice == "multiply" or user_choice == "3":
        return True
    elif user_choice == "divide" or user_choice == "4":
        return True
    else:
        return False


while True:
    print ("What would you like to do? \n\n 1. Add \n 2. Subtract \n 3. Multiply \n 4. Divide \n 5. Exit\n")
    user_choice = input("Enter your choice: ")
    print("\n")
    user_choice = user_choice.lower()
    
    if user_choice == "exit" or user_choice == "5":
        print("Goodbye!")
        break
    
    if check_user_choice(user_choice) == False:
         print("Invalid input. Try again:")
    else:
        print(f"Which numbers do you want to {user_choice}?\n")
        number1 = int(input("First number: "))
        number2 = int(input("Second number: "))
        print("\n")
        
        if user_choice == "add" or user_choice == "1":
            print("Result: ", add(number1, number2), "\n")
        elif user_choice == "subtract" or user_choice == "2":
            print("Result: ", subtract(number1, number2), "\n")
        elif user_choice == "multiply" or user_choice == "3":
            print("Result: ", multiply(number1, number2), "\n")
        elif user_choice == "divide" or user_choice == "4":
            print("Result: ", divide(number1, number2), "\n")
        
