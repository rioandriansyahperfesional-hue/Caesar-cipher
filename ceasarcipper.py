"""Caesar Cipher: encrypt and decrypt text by shifting letters in the alphabet."""

ALPHABET_SIZE = 26  # Number of letters in the English alphabet


def shift_character(character, shift_amount):
    """Shift a single character by shift_amount positions."""
    # Handle uppercase letters (A-Z)
    if character.isupper():
        base_code = ord("A")
    # Handle lowercase letters (a-z)
    elif character.islower():
        base_code = ord("a")
    # Leave non-letter characters (digits, spaces, symbols) unchanged
    else:
        return character

    # Convert letter to 0-25, apply the shift with wrap-around, convert back
    original_index = ord(character) - base_code
    shifted_index = (original_index + shift_amount) % ALPHABET_SIZE
    return chr(base_code + shifted_index)


def encrypt(plaintext, shift_key):
    """Encrypt plaintext using the given shift key."""
    ciphertext = ""
    for character in plaintext:
        ciphertext += shift_character(character, shift_key)
    return ciphertext


def decrypt(ciphertext, shift_key):
    """Decrypt ciphertext by shifting in the opposite direction."""
    plaintext = ""
    for character in ciphertext:
        plaintext += shift_character(character, -shift_key)
    return plaintext


def main():
    # Ask the user which operation to perform
    choice = input("Choose mode - (E)ncrypt or (D)ecrypt: ").strip().upper()
    message = input("Enter your message: ")

    # Make sure the shift key is a valid integer
    try:
        shift_key = int(input("Enter shift key (e.g. 3): "))
    except ValueError:
        print("Error: shift key must be an integer.")
        return

    if choice == "E":
        print("Encrypted message:", encrypt(message, shift_key))
    elif choice == "D":
        print("Decrypted message:", decrypt(message, shift_key))
    else:
        print("Error: invalid mode. Please choose E or D.")


# Run the program only when this file is executed directly
if __name__ == "__main__":
    main()