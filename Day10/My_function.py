
# def Name_format(f,l):
#     f= input("Enter the First name: \n")
#     l = input("Enter The Last name: \n")

#     return f.title() + ' ' + l.title()

# print(Name_format())

# Return Functionality

# def name (text):
#     return text + text

# def name2(text):
#     return text.title()

# print(name("rohan"))
# print(name2(text="rohan"))
# print(name2(name('rohan patil')))

def name_format(first_name, last_name):
    
    if not first_name or not last_name:
        return "You didn't provide valid inputs."

    fname = first_name.title()
    lname = last_name.title()

    return f"Result: {fname} {lname}"

print(name_format(input("Enter the First name: \n"), input("Enter The Last name: \n")))