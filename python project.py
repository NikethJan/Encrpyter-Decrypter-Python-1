import random
def encrypt(word):
    encrypted = ""
    keys = []
    for letter in word:
        if letter.isalpha():
            key= random.randint(1,25)
            keys.append(key)
            if letter.isupper():
                base= ord('A')
            else: 
                base= ord('a')
            new_letter = chr((ord(letter) - base + key) % 26 + base)
            encrypted += new_letter
        else:
            encrypted += letter
    return encrypted, keys

def decrypt(word, keys):
    decrypted = ""
    key_index = 0
    for letter in word:
        if letter.isalpha():
            key = keys[key_index]
            if letter.isupper() :
                base= ord('A')
            else:
                base=ord('a')
            original_letter = chr((ord(letter) - base - key) % 26 + base)
            decrypted += original_letter
            key_index += 1
        else:
            decrypted += letter
    return decrypted
print("\n--- ENCRYPTION SYSTEM ---")
print("1. Encrypt a word")
print("2. Decrypt a word")
choice = input("Enter your choice: ")
if choice == "1":
    word = input("Enter the word: ")
    encrypted, keys = encrypt(word)
    print("Encrypted word:", encrypted)
    print("Encryption keys:", keys)
elif choice == "2":
    word = input("Enter the encrypted word: ")
    keys = list(map(int, input("Enter the keys separated by spaces: ").split()))
    decrypted = decrypt(word, keys)
    print("Decrypted word:", decrypted)
else:
    print("invalid choice")

      
     