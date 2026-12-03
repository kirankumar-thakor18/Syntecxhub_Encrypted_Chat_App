
from Crypto.Random import get_random_bytes
from security.encryption import encrypt_message, decrypt_message

key = get_random_bytes(32)
message = "Hello Bhai! This is my secure chat."
print("Original Message:", message)
nonce, ciphertext, tag = encrypt_message(message, key)
print("\nEncrypted Message:", ciphertext.hex())

decrypted_message = decrypt_message(
    nonce, ciphertext, tag, key
)

print("\nDecrypted Message:", decrypted_message)

if message == decrypted_message:
    print("\nSUCCESS: Encryption and Decryption Working!")
else:
    print("\nFAILED: Something went wrong!")


# Test message tampering
print("\nTesting message tampering...")

try:
    modified_ciphertext = bytearray(ciphertext)
    modified_ciphertext[0] ^= 1

    decrypt_message(
        nonce,
        bytes(modified_ciphertext),
        tag,
        key
    )

    print("WARNING: Tampering was not detected!")

except ValueError:
    print("SUCCESS: Tampering detected!")

