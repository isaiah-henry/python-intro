# 1.Concatenate "Thirty", "Days", "Of" and "Python" into a single string, with spaces.
# 2.Concatenate "Coding", "For" and "All" into a single string, with spaces.
# 3.Create a variable named company with the value "Coding For All".
# 4.Print the company variable.
# 5.Print the length of company.
# 6.Convert the string to uppercase using .upper().
# 7.Convert the string to lowercase using .lower().
# 8.Format the string using .capitalize(), .title() and .swapcase().
# 9.Extract the first word using slicing.
# 10.Check whether the string contains "Coding" using a suitable method or operator.
# 11.Replace "Coding" with "Python" in "Coding For All".
# 12.Change "Python for Everyone" to "Python for All" using .replace() or another suitable method.
# 13.Split "Coding For All" using spaces as the separator.
# 14.Split the following string at the commas:
# 15.Retrieve the character at index 0 in "Coding For All".
# 16 Determine the last index of "Coding For All".
# 17 Retrieve the character at index 10 in "Coding For All".
# 18 Generate an acronym for "Python For Everyone".
# 19 Generate an acronym for "Coding For All".
# 20 Use .index() to find the first occurrence of C in "Coding For All".
# 21 Use .index() to find the first occurrence of F in "Coding For All".
# 22 Use .rfind() to find the last occurrence of lowercase l in "Coding For All People".


# exercises 1-5
python_30_days = "Thirty " + "Days " + "Of " + "Python"
company = "Coding " + "For " + "All"
company_people = "Company For All People"
print(company)
print(len(company))

# exercises 6-10
print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.title())
print(company.swapcase())
print(company[0:6])
print("Coding" in company)

# exercises 11-15
python_for_all = "Python " + "For " + "Everyone"
print(company.replace("Coding", "Python"))
print(python_for_all.replace("Everyone", "All"))
print(company.split(" "))

companies = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(companies.split(", "))
print(company[0])

# exercises 16-22
print(company.rfind("l"))
print(company[10])
print(python_for_all[0] + python_for_all[7] + python_for_all[11])
print(company[0] + company[7] + company[11])
print(company.index("C"))
print(company.index("F"))
print(company_people.rfind("l"))

# exercises 23-27
#23	Find the first occurrence of because using .index() or .find().
#24	Find the last occurrence of because using .rindex().
#25	Extract because because because using slicing.

sentence = "You cannot end a sentence with because because because is a conjunction"
print(sentence.index("because"))
print(sentence.rindex("because"))

first_last_because = sentence[31 : 54]
print(first_last_because)

#Check whether "Coding For All" starts with "Coding".
#29	Check whether "Coding For All" ends with "coding".
#30	Remove the surrounding whitespace from "   Coding For All     ".
#31	Determine which of "30DaysOfPython" and "thirty_days_of_python" returns True when using .isidentifier().
#32	Join ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon'] using "# " as the separator.

print(company.startswith("Coding"))
print(company.endswith("coding"))

coding_for_all_no_spaces = ("   Coding For All     ").strip()
print(coding_for_all_no_spaces)
print("30DaysOfPython".isidentifier())
print("thirty_days_of_python".isidentifier())

python_list = ["Django", "Flask", "Bottle", "Pyramid", "Falcon"]
python_list = python_list.join(python_list, "#")
print(python_list)