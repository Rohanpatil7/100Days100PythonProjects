import Assci_art
def add(a, b):
    return a + b

def sub(a,b):
    return a - b

def multi(a,b):
    return a * b

def divid(a,b):
    return a / b

# TO DO 2: add this functions into dictionaries as value

operation = {
    '+': add,
    '-':sub,
    '*':multi,
    '/':divid
}

# TO DO 3: USe Dictinory operation to perform the calculation.Multiple 3*4 usig dict key "*" 
# print(operation['*'](3,4))

def calculator():
    print(Assci_art.logo)
    should_accumulate = True
    a = int(input("Enter Fisrt Number: "))

    while should_accumulate:
        for keys in operation:
            print(keys)
        operatin_key = input("choose the operation: ")
        b = int(input("Enter Second Number: "))
        answer = operation[operatin_key](a,b)
        print(f"{a} {operatin_key} {b} = {answer}")

        should_continue = input(f"type 'y' to continue calculation with {answer}, otherwise 'n' to stop").lower()

        if should_continue == 'y':
            a = answer   
        else:
            should_accumulate = False
            print("\n" * 20)
            calculator()

calculator()