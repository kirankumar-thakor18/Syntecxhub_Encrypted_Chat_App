
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes


def encrypt_message(message, key):
    nonce = get_random_bytes(12)

    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)

    ciphertext, tag = cipher.encrypt_and_digest(
        message.encode("utf-8")
    )

    return nonce, ciphertext, tag


def decrypt_message(nonce, ciphertext, tag, key):
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)

    plaintext = cipher.decrypt_and_verify(
        ciphertext, tag
    )

    return plaintext.decode("utf-8")

import json
import base64


def encrypt_for_network(message, key):
    nonce, ciphertext, tag = encrypt_message(message, key)

    packet = {
        "nonce": base64.b64encode(nonce).decode("ascii"),
        "ciphertext": base64.b64encode(ciphertext).decode("ascii"),
        "tag": base64.b64encode(tag).decode("ascii")
    }

    return json.dumps(packet).encode("utf-8")


def decrypt_from_network(data, key):
    packet = json.loads(data.decode("utf-8"))

    nonce = base64.b64decode(packet["nonce"])
    ciphertext = base64.b64decode(packet["ciphertext"])
    tag = base64.b64decode(packet["tag"])

    return decrypt_message(nonce, ciphertext, tag, key)
