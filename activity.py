
#print("=== Password Entry Simulator ===")
# TODO 1: Create a variable named 'password' and store the correct password as a string.
# Example: password = "python123"
# TODO 2: Create a variable named 'attempts' and set it to 0.
# This will count how many times the user tries to log in.
# TODO 3: Ask the user to enter their password using input() and store it in a variable called 'user_input'.
# Example: user_input = input("Enter your password: ")
# TODO 4: Create a while loop that runs while the user's input is NOT equal to the password
# AND the number of attempts is less than 2 (since we start counting at 0).
# Inside the loop:
#   - Print "Incorrect! Try again."
#   - Add 1 to the attempts variable.
#   - Ask the user for input again.
# TODO 5: After the loop ends, use an if/else statement:
#   - If the user entered the correct password, print "Access Granted ✅"
#   - Otherwise, print "Access Denied 🚫"


print("=== Password Entry Simulator ===")
password = "Gladiator"
attempts = 0
user_input = input("Enter Your Password: ")
while attempts < 2:
    attempts += 1

    if user_input == password:
        print("access Granted")

    else:
        print("Access Denied!")







