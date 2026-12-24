#Get user input using input(“Enter your age: ”). 
#If user is 18 or older, give feedback: You are old enough to drive. 
#If below 18 give feedback to wait for the missing amount of years. Output:

user_input = int(input("Enter your age: "))
years_before_eligable  = 18 - user_input

if user_input <= 0:
    print("Please enter valid age")
elif user_input >= 18:
    print("You are old enough to drive")
else:
    print(f"Please wait {years_before_eligable} years")