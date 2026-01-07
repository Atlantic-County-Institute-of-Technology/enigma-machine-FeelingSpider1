# beginning of the project
encrypted_text = []
decrypted_text = []
import os
# main menu
def main():
    while True:
        print("Welcome to the Enigma Machine aka the Sigma Machine! What do you wanna do?")
        print('[1]. Do a custom vigenere cipher of a word')
        print("[2]. Encrypt a file")
        print("[3]. Decrypt a file")
        print("[5]. Leave the machine like a beta")

        while True:
            try:
                selection = int(input("Select Now: "))
                break
            except ValueError:
                print("Okay lets see what we have here. Wait what? why cant I read this? Wait? What is wrong this is impossible! WAI-ERROR: NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO.null")
                exit()
        match selection:
            case 1:
                cipher()
            case 2:
                encrypt()
            case 3:
                decrypt()
            case 4:
                print(
                    "Thank you for selecting me as you're truely amazing Sigm-ERR.null ")
                exit()
            case _:
                print("1-4 ONLY!")
                exit()
# the cipher
def generate_key(msg, thegauardian):
    thegauardian = list(thegauardian)
    if len(msg) == len(thegauardian):
        return thegauardian
    else:
        for i in range(len(msg) - len(thegauardian)):
            thegauardian.append(thegauardian[i % len(thegauardian)])
    return "".join(thegauardian)

def encrypt_vigenere(msg, thegauardian):
    global encrypted_text
    encrypted_text = []
    thegauardian = generate_key(msg, thegauardian)
    for i in range(len(msg)):
        char = msg[i]
        if char.isupper():
            encrypted_char = chr((ord(char) + ord(thegauardian[i]) - 2 * ord('A')) % 26 + ord('A'))
        elif char.islower():
            encrypted_char = chr((ord(char) + ord(thegauardian[i]) - 2 * ord('a')) % 26 + ord('a'))
        else:
            encrypted_char = char
        encrypted_text.append(encrypted_char)
    return "".join(encrypted_text)
#when it decrypts the cipher
def decrypt_vigenere(msg, thegauardian):
    global decrypted_text
    decrypted_text = []
    thegauardian = generate_key(msg, thegauardian)
    for i in range(len(msg)):
        char = msg[i]
        if char.isupper():
            decrypted_char = chr((ord(char) - ord(thegauardian[i]) + 26) % 26 + ord('A'))
        elif char.islower():
            decrypted_char = chr((ord(char) - ord(thegauardian[i]) + 26) % 26 + ord('a'))
        else:
            decrypted_char = char
        decrypted_text.append(decrypted_char)
    return "".join(decrypted_text)

def cipher():
    phrase = input("Input your word here please: ")
    thegauardian = "KEY"
    encrypted_text = encrypt_vigenere(phrase, thegauardian)
    print(f"The Ciphered word: {encrypted_text}")
    decrypted_text = decrypt_vigenere(encrypted_text, thegauardian)
    print(f"The un-ciphered word: {decrypted_text}")


# encrypts a file
def encrypt():
    message = input(" Enter ur message here: ")
    filename = input(" Where do you want it to go: ")

    if os.path.exists(filename):
        print(f"\n Bruh '{filename}' already exists.")
        choice = input("\n Do you want to (O)verwrite or write to a (N)ew file? ").upper()

        if choice == 'N':

            filename = input("\n[-] Enter new filename: ")
        elif choice != 'O':

            print(" Invalid choice. Operation cancelled.\n")
            return
    try:

        with open(filename, 'w') as file:
            file.write(message)
        print(f"\n You wrote it to '{filename}'.\n")

    except Exception as e:
        # if there is any issue, error out
        print(f"\n ou messed up i cant write to: {e}\n")

# decrypts a file

def decrypt():
    filename = input(" enter the full filename to read: ")

    try:

        with open(filename, 'r') as file:
            contents = file.read()
            print(f" Heres the stuff inside '{filename}'\n:")
            print("   " + contents + "\n")

    except FileNotFoundError:

        print(f"\n Dude! you typed it wrong because '{filename}' is not found.\n"
            f"\n Did you make sure to enter the filename correctly?\n")

    except Exception as e:
        print(f" I CANT READ '{filename}': {e}\n")


main()
if __name__ == '__main__':
    main()

