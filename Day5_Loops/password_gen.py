import random
# Numbers (1 to 9 as strings)
numbers_str = ['1', '2', '3', '4', '5', '6', '7', '8', '9']

# Uppercase Alphabet
uppercase = [
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
]

# Common Symbols (Standard ASCII punctuation)
symbols = [
    '!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/',
    ':', ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', '_', '`', '{', '|', '}', '~'
]

# nr_letters = int(input("Enter how many letters would you like in you passsword: \n"))
# nr_numbers = int(input("Enter how many number would you like in you passsword: \n"))
# nr_symbols = int(input("Enter how many symbols would you like in you passsword: \n"))


# Easy Level

# password_list= ""

# for char in range(0,nr_letters):
#     password_list += random.choice(uppercase)

# for symbol in range(0,nr_symbols):
#     password_list += random.choice(symbols)

# for num in range(0,nr_numbers):
#     password_list += random.choice(numbers_str)

# print(password_list)



# # Hard Level
# password_list= []

# for char in range(0,nr_letters):
#     password_list.append(random.choice(uppercase))

# for symbol in range(0,nr_symbols):
#     password_list.append(random.choice(symbols))

# for num in range(0,nr_numbers):
#     password_list.append(random.choice(numbers_str))

# print(password_list)
# random.shuffle(password_list)
# print(password_list)

# password = ""
# for item in password_list:
#     password += item

# print(password)

# Improved Version ----- Automatice password generator


nr_letters = random.randint(1,10)
nr_numbers = random.randint(1,10)
nr_symbols = random.randint(1,10)


password_list= []

for char in range(0,nr_letters):
    password_list.append(random.choice(uppercase))

for symbol in range(0,nr_symbols):
    password_list.append(random.choice(symbols))

for num in range(0,nr_numbers):
    password_list.append(random.choice(numbers_str))

print(password_list)
random.shuffle(password_list)
print(password_list)

password = ""
for item in password_list:
    password += item

print(password)