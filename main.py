def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


print("=" * 50)
print("        CAESAR CIPHER ENCRYPTION TOOL")
print("=" * 50)

message = input("\nEnter your message: ")
shift = int(input("Enter shift key: "))

encrypted_text = encrypt(message, shift)
decrypted_text = decrypt(encrypted_text, shift)

print("\n" + "-" * 50)
print("Encrypted Text :", encrypted_text)
print("Decrypted Text :", decrypted_text)
print("-" * 50)

print("\nEncryption and Decryption completed successfully!")
print("=" * 50)