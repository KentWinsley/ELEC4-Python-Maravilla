
# Name: Kent Winsley R. Maravilla
# Section: IV-BSIT-C
# Activity: P6 - Recursion Toolkit
# Date: December 4, 2026


# Base case: 0! and 1! are both 1.
# Recursive call: multiplies n by the factorial of n - 1.
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base cases: F(0) = 0 and F(1) = 1.
# Recursive call: adds the two previous Fibonacci numbers.
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: the sum up to 0 is 0.
# Recursive call: adds n to the sum of all numbers before it.
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: returns False when the index reaches the end of the list.
# Recursive call: checks the next list item using index + 1.
def search(items, target, index=0):
    if index >= len(items):
        return False

    # Check whether the current item matches the target.
    if items[index] == target:
        return True

    return search(items, target, index + 1)


def main():
    # Display the student's name and section for identification.
    print("Kent Winsley R. Maravilla - IV-BSIT-C")

    # Keep displaying the menu until the user chooses to exit.
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum from 1 to n")
        print("4. Search a List")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "5":
            print("Exiting Recursion Toolkit.")
            break

        # Handle invalid numeric input without stopping the program.
        try:
            if choice == "1":
                n = int(input("Enter a non-negative integer: "))

                if n < 0:
                    print("Please enter zero or a positive number.")
                else:
                    print("Factorial:", factorial(n))

            elif choice == "2":
                n = int(input("Enter the number of Fibonacci terms: "))

                if n < 1:
                    print("Please enter at least 1 term.")
                else:
                    # The nth term uses index n - 1 because indexing starts at 0.
                    print("Nth term:", fibonacci(n - 1))

                    # Generate and display the first n Fibonacci terms.
                    terms = [fibonacci(i) for i in range(n)]
                    print("First", n, "terms:", terms)

            elif choice == "3":
                n = int(input("Enter a non-negative integer: "))

                if n < 0:
                    print("Please enter zero or a positive number.")
                else:
                    print("Sum:", sum_numbers(n))

            elif choice == "4":
                # Split the entered words into a list for recursive searching.
                items = input("Enter words separated by spaces: ").split()
                target = input("Enter the value to search for: ")

                print("Found:", search(items, target))

            else:
                print("Invalid choice. Please select 1 to 5.")

        except ValueError:
            print("Invalid input. Please enter a whole number where required.")


# Run main() only when this file is executed directly.
if __name__ == "__main__":
    main()
