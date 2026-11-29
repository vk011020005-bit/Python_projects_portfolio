def encrypt(text):
    result = ""

    for char in text:
        if char.isalpha():
            shift = ord(char) + 3

            if char.isupper():
                if shift > ord('Z'):
                    shift -= 26
            else:
                if shift > ord('z'):
                    shift -= 26

            result += chr(shift)
        else:
            result += char

    return result

def decrypt(text):
    result = ""

    for char in text:
        if char.isalpha():
            shift = ord(char) - 3

            if char.isupper():
                if shift < ord('A'):
                    shift += 26
            else:
                if shift < ord('a'):
                    shift += 26

            result += chr(shift)
        else:
            result += char

    return result

# Read original file
with open("message.txt", "r") as file:
    data = file.read()

# Encrypt the content
encrypted_data = encrypt(data)

# Save encrypted content
with open("encrypted.txt", "w") as file:
    file.write(encrypted_data)

print("File Encrypted Successfully!")
print("Encrypted Text:", encrypted_data)

# Read encrypted file
with open("encrypted.txt", "r") as file:
    encrypted_text = file.read()

# Decrypt the content
decrypted_data = decrypt(encrypted_text)

# Save decrypted content
with open("decrypted.txt", "w") as file:
    file.write(decrypted_data)

print("File Decrypted Successfully!")
print("Decrypted Text:", decrypted_data)