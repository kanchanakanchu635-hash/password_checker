def caesar_cipher(text, shift, mode):
    result = ""
    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted_char = chr((ord(char) - base + shift) % 26 + base)
            result += shifted_char
        else:
            result += char
    return result


if __name__ == "__main__":
    message = input("Enter your message: ")
    key = int(input("Enter the shift value (key, e.g., 3): "))

    encrypted_text = caesar_cipher(message, key, "encrypt")
    decrypted_text = caesar_cipher(encrypted_text, key, "decrypt")

    print("\n--- Caesar Cipher Results ---")
    print(f"Original Message : {message}")
    print(f"Shift Key        : {key}")
    print(f"Encrypted Output : {encrypted_text}")
    print(f"Decrypted Output : {decrypted_text}")
