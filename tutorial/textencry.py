import random
import string

chars = " " + string.punctuation + string.ascii_letters + string.hexdigits

chars = list(chars)
key = chars.copy()

random.shuffle(key)
# print(key)



# for  encryption
def encryption():
    plain_text = input("Enter a message to encryption: ")
    cipher_text = ""

    for letter in plain_text:
        index = chars.index(letter)
        cipher_text += key[index]
    print("")
    print(f"Original message: {plain_text}")
    print(f"Encrypted message: {cipher_text}")


# for decrypt
def decrypt():
    cipher_text = input("Enter a message to decode: ")
    plain_text = ""

    for letter in cipher_text:
        index = key.index(letter)
        plain_text += chars[index]
    print("")
    print(f"Cyphered message: {cipher_text}")
    print(f"Decrypt message: {plain_text}")


is_running = True
while is_running:
    choice = input("Enter E for encription and D for decode: ")
    if choice.upper() == "E":
        encryption()
    elif choice.upper() == "D":
        decrypt()
    else:
        print("Character you entered is invalid")
    print("*****************************")
    

