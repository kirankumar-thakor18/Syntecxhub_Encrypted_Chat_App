
from security.key_exchange import load_or_create_key
from security.encryption import (
    encrypt_for_network,
    decrypt_from_network
)

# Load secret key
key = load_or_create_key()

# Original message
message = "Hello! This is my encrypted chat."

print("Original:", message)

# Encrypt message into network packet
encrypted_packet = encrypt_for_network(message, key)

print("\nEncrypted Packet:")
print(encrypted_packet.decode("utf-8"))

# Decrypt received packet
decrypted_message = decrypt_from_network(
    encrypted_packet, key
)

print("\nDecrypted:", decrypted_message)

# Verify result
if message == decrypted_message:
    print("\nSUCCESS: Secure packet working!")
else:
    print("\nFAILED!")
