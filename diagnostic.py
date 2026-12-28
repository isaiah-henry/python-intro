#Write the code that creates three variables:

#hours: the full hours parked
#minutes: the minutes left over
#fine: True if the car was parked for more than 2 hours and the driver is not a resident, otherwise False

#It should work for any length of stay. What's your code, and what value does each of the three variables get here?



minutes_parked = "135"
is_resident = False

hours = int(minutes_parked) // 60
minutes_leftover = int(minutes_parked) % 60

total_time = hours + minutes_leftover / 60

fine = total_time > 2 and is_resident == False

