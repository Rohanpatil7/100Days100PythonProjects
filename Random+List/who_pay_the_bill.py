import random

person = ["Rohan","Kitan","Harsha","Sreya","Lili"]

# Method 1 : random.randint()
# num = random.randint(1,len(person))

# if num == 1:
#     print(person[0])
# elif num == 2:
#     print(person[1])
# elif num == 3:
#     print(person[2])
# elif num == 4:
#     print(person[3])
# else:
#     print(person[-1])

# Method 2 : random.choice() <---------- Recomended

print(random.choice(person))
