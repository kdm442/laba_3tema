# Laboratory Work №2: Using while and for loops in Python
# Task 1: Fibonacci sequence
# Version: 1.0
# Developer: Ivanov I.I.
# Date: 13.10.2025
# The program calculates the Fibonacci number by its index, entered by the user. The result is displayed on the screen.

def fib(n):
    if n == 1:
        return 1
    elif n == 2:
        return 2
    return fib(n-1)+fib(n-2)

def main():
    while True:
        try:
            n = int(input("Enter the order number of the Fibonacci sequence element: "))
            if n < 0:
                print("Please enter a non-negative integer")
                continue
            print(f"The Fibonacci number at position {n} is {fib(n)}")
        except ValueError:
            print("Invalid input. Please enter an integer")
            continue
        while True:
                quit_choice = input("Do you want to continue? (y/n): ").lower().strip()
                if quit_choice in ('y', 'yes'):
                    break  
                elif quit_choice in ('n', 'no'):
                    print("Program finished.")
                    return  
                else:
                    print("Please enter 'y' for yes or 'n' for no.")
                    

if __name__ == "__main__":
    main()  
        

