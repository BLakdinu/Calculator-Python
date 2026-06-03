#TODO: Write the functions for arithmetic operations here
#These functions should cover Task 2

calculation_history = []

def add(first_number, second_number):
    return first_number + second_number

def subtract(first_number, second_number):
    return first_number - second_number

def multiply(first_number, second_number):
    return first_number * second_number

def divide(first_number, second_number):
    return first_number / second_number

def power(first_number, second_number):
    return first_number ** second_number

def remainder(first_number, second_number):
    return first_number % second_number

def calculation_zero(result_zero):
    calculation_zero = result_zero
            
    calculation_history.append(calculation_zero)

#-------------------------------------
#TODO: Write the select_op(choice) function here
#This function should cover Task 1 (Section 2) and Task 3

def history():
    if len(calculation_history) == 0:
        print("No past calculations to show")
    else:
        for item in calculation_history:
            print(item)


def select_op(choice):

    if choice == "#":
        return -1

    if choice == "$":
        calculation_history.clear()
        return 0

    if choice == "?":
        history()
        return 0

    if choice in ("+", "-", "*", "/", "^", "%"):

        first_number = input("Enter first number: ")
        print(first_number)

        if "$" in first_number:
            return 0

        if "#" in first_number:
            return -1

        first_number = float(first_number)

        second_number = input("Enter second number: ")
        print(second_number)

        if "$" in second_number:
            return 0

        if "#" in second_number:
            return -1

        second_number = float(second_number)

        try:

            if choice == "+":
                result = add(first_number, second_number)

            elif choice == "-":
                result = subtract(first_number, second_number)

            elif choice == "*":
                result = multiply(first_number, second_number)

            elif choice == "/":
                result = divide(first_number, second_number)

            elif choice == "^":
                result = power(first_number, second_number)

            elif choice == "%":
                result = remainder(first_number, second_number)
                
            calculation = f"{first_number} {choice} {second_number} = {result}"
            print(calculation)

            # Save calculation in history
            calculation_history.append(calculation)
            
            
            
            
        except ZeroDivisionError as e:
            print(e)
            print(f"{first_number} {choice} {second_number} = None")
            result_zero = f"{first_number} {choice} {second_number} = None"
            return calculation_zero(result_zero)
        

        except Exception:
            print("Something Went Wrong")

        return 0

    print("Unrecognized operation")
    return 0


# End the select_op(choice) function here
#-------------------------------------
# This is the main loop. It covers Task 1 (Section 1)
# YOU DO NOT NEED TO CHANGE ANYTHING BELOW THIS LINE

while True:
    print("Select operation.")
    print("1.Add      : + ")
    print("2.Subtract : - ")
    print("3.Multiply : * ")
    print("4.Divide   : / ")
    print("5.Power    : ^ ")
    print("6.Remainder: % ")
    print("7.Terminate: # ")
    print("8.Reset    : $ ")
    print("8.History  : ? ")

    # take input from the user
    choice = input("Enter choice(+,-,*,/,^,%,#,$,?): ")
    print(choice)

    if select_op(choice) == -1:
        # program ends here
        print("Done. Terminating")
        exit()