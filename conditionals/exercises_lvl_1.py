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

# Compare the values of my_age and your_age using if … 
# else. Who is older (me or you)? Use input(“Enter your age: ”)
# to get the age as input. You can use a nested condition to print 
# 'year' for 1 year difference in age, 'years' for bigger differences,
#  and a custom text if my_age = your_age. Output:

my_age = 24
user_age = int(input("Whats your age: "))

if my_age > user_age:
    print(f"You are {my_age - user_age} years younger than me")
elif my_age < user_age:
    print(f"You are {user_age - my_age} years older than me")
else:
    print("We are the same age")

# Get two numbers from the user using input prompt.
# If a is greater than b return a is greater than b, 
# if a is less b return a is smaller than b, else a is equal to b. Output:

user_a = int(input("Provide an integer: "))
user_b = int(input("Provide a 2nd integer: "))

if user_a > user_b:
    print(f"{user_a} is greater than {user_b}")
elif user_a < user_b:
    print(f"{user_a} is less than {user_b}")
else:
    print(f"{user_a} is the same as {user_b}")



