Aplha_symbol = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', '!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/', ':', ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', '_', '`', '{', '|', '}', '~']



# Task 1 : Create function called 'Encrypt' that takes original text and shift input
# hello
# def encrypt(original_text,shift_count):
#     # Task 2: Inside encrypt function. shift each letter of the original text forward in aplha_symbol by the shift amount and print ecrypted text.
#     cipher_text = "" # j

#     for letter in original_text:
#         shifted_potision = Aplha_symbol.index(letter)+shift_count # h index = 7 after shift by 2 we get new index 9 , it runs for each leeter in original text
#         shifted_potision = shifted_potision % len(Aplha_symbol) # handling list index out of range Error
#         cipher_text += Aplha_symbol[shifted_potision] # index 9 = letter j and this j added into cipher text

#     print(f"here is encoded text : {cipher_text}")


# Decruption function
# def decrypt(original_text,shift_count):

#     decrypted_text = ""

#     for letter in original_text:
#         shifted_potision = Aplha_symbol.index(letter) - shift_count
#         shifted_potision = shifted_potision % len(Aplha_symbol)
#         decrypted_text += Aplha_symbol[shifted_potision]

#     print(f"Here is the Original_text : {decrypted_text}")

# #encrypt(original_text=text,shift_count=shift) 
# decrypt(original_text=text,shift_count=shift)


def caesar(original_text,shift_count,encode_or_decode):
    output_text = "" # j
    
    if encode_or_decode =='decode':
        shift_count *= -1 # the shift_count will get replace with this multipled value in the following code

    for letter in original_text:

        if letter not in Aplha_symbol:
             output_text += letter
        else:   
            shifted_potision = Aplha_symbol.index(letter)+shift_count # h index = 7 after shift by 2 we get new index 9 , it runs for each leeter in original text
            shifted_potision = shifted_potision % len(Aplha_symbol) # handling list index out of range Error
            output_text += Aplha_symbol[shifted_potision] # index 9 = letter j and this j added into cipher text

    print(f"here is {encode_or_decode}d text : {output_text}")


should_continue = True

while should_continue:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    caesar(original_text=text,shift_count=shift,encode_or_decode = direction)

    restart = input("type 'yes' if you want to try again, otherwise 'no' \n").lower()

    if restart == 'no':
        should_continue = False
        print("sayonara !!")