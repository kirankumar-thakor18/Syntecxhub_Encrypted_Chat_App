
from security.encryption import (
    encrypt_for_network,
    decrypt_from_network
)
from security.key_exchange import load_or_create_key

key = load_or_create_key()

message = "This is a secure message"

# Encrypt message
packet = encrypt_for_network(message, key)

# Change one byte in encrypted packet
tampered_packet = bytearray(packet)
tampered_packet[-5] ^= 1

try:
    decrypt_from_network(bytes(tampered_packet), key)
    print("FAILED: Tampered message was accepted!")

except ValueError:
    print("SUCCESS: Tampered message rejected!")
