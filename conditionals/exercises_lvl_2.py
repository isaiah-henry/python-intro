#Write a code which gives grade to students according to theirs scores:
#90-100, A
#80-89, B
#70-79, C
#60-69, D
#0-59, F

def main():
    user_grade = int(input("Grade: "))

    while user_grade > 100 or user_grade < 0:
        user_grade = int(input("Enter a valid grade: "))
    if user_grade >= 90:
        print("A")
    elif user_grade >= 80:
        print("B")
    elif user_grade >= 70:
        print("C")
    elif user_grade >= 60:
        print("D")
    else:
        print("F")

if __name__ == "__main__":
    main()