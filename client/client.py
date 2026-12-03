import logging
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import socket
import threading

from security.encryption import encrypt_for_network, decrypt_from_network
from security.key_exchange import load_or_create_key
from security.network_utils import send_packet, receive_packet

HOST = "127.0.0.1"
PORT = 5000

key = load_or_create_key()

LOG_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "logs"
)

os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    filename=os.path.join(LOG_DIR, "chat.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def receive_messages(client):
    while True:
        try:
            packet = receive_packet(client)
            message = decrypt_from_network(packet, key)

            print("\nReceived:", message)
            logging.info(f"Received message: {message}")

        except ConnectionError:
            print("\nServer disconnected.")
            break

        except (OSError, ValueError, KeyError) as error:
            print("\nMessage receiving error:", error)
            break

    try:
        client.close()
    except OSError:
        pass


def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))
        print("Connected to chat server!")
        print("Messages are encrypted using AES.")
        print("Type your message. Type /quit to exit.")

        receiver = threading.Thread(
            target=receive_messages,
            args=(client,),
            daemon=True
        )
        receiver.start()

        while True:
            message = input("You: ")

            if message.lower() == "/quit":
                break

            encrypted_packet = encrypt_for_network(message, key)
            logging.info(f"Sent message: {message}")
            send_packet(client, encrypted_packet)

    except ConnectionRefusedError:
        print("Server is not running!")

    except OSError as error:
        print("Connection error:", error)

    finally:
        client.close()
        print("Client disconnected.")


if __name__ == "__main__":
    start_client()