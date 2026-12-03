
import os
import secrets

KEY_FILE = os.path.join(
    os.path.dirname(__file__),
    "chat.key"
)


def load_or_create_key():
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as file:
            key = file.read()

        if len(key) != 32:
            raise ValueError("Invalid key file!")

        return key

    key = secrets.token_bytes(32)

    with open(KEY_FILE, "xb") as file:
        file.write(key)

    return key
