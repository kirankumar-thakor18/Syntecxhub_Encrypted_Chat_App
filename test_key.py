
from security.key_exchange import load_or_create_key

key = load_or_create_key()

print("Key generated successfully!")
print("Key length:", len(key), "bytes")
print("AES-256 key:", "Valid" if len(key) == 32 else "Invalid")
