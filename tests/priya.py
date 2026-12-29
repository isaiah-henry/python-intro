#This one has no hints. A company creates a username for each new starter
#from the first letter of their first name followed by their full last name, all in lowercase:
#What code would you write to store the username in a variable called username, 
#then print exactly Welcome Priya, your username is pshah.? It should work for any name.

first_name = "Priya"
last_name = "Shah"

new_first_name = first_name.strip().lower()
new_last_name = last_name.strip().lower()

username = new_first_name[0] + new_last_name
print(f"Welcome {first_name}, your username is {username}")