#Write a program that prompts the user for a month and 
#determines the corresponding season using the following classifications.


def main():
    month_input = input("Month: ").title().strip()

    autumn = ["September", "October", "November"]
    winter = ["December", "January", "February"]
    spring = ["March", "April", "May"]
    summer = ["June", "July", "August"]

    if month_input in autumn:
        print("Autumn")
    elif month_input in winter:
        print("Winter")
    elif month_input in spring:
        print("Spring")
    elif month_input in summer:
        print("Summer")
    else:
        print("Invalid month")

if __name__ == "__main__":
    main()

