import logging
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import socket
import threading

from security.network_utils import send_packet, receive_packet

HOST = "127.0.0.1"
# Create logs folder if it does not exist
LOG_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "logs"
)

os.makedirs(LOG_DIR, exist_ok=True)

# Configure logging
logging.basicConfig(
    filename=os.path.join(LOG_DIR, "chat.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

PORT = 5000

clients = []
clients_lock = threading.Lock()


def broadcast(packet, sender):
    with clients_lock:
        connected_clients = clients.copy()

    for client in connected_clients:
        if client != sender:
            try:
                send_packet(client, packet)
            except (OSError, ConnectionError):
                remove_client(client)


def remove_client(client):
    with clients_lock:
        if client in clients:
            clients.remove(client)

    try:
        client.close()
    except OSError:
        pass


def handle_client(client, address):
    print(f"Connected: {address}")
    logging.info(f"Client connected: {address}")

    try:
        while True:
            packet = receive_packet(client)

            print(f"Encrypted packet received from {address}")
            logging.info(
    f"Encrypted packet received from {address}, Size: {len(packet)} bytes"
)
            print(f"Packet size: {len(packet)} bytes")

            broadcast(packet, client)

    except (OSError, ConnectionError, ValueError) as error:
        print(f"Connection ended: {address} - {error}")

    finally:
        remove_client(client)
        print(f"Disconnected: {address}")
        logging.info(f"Client disconnected: {address}")


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind((HOST, PORT))
    server.listen()

    print(f"Server running on {HOST}:{PORT}")
    print("Waiting for clients...")

    try:
        while True:
            client, address = server.accept()

            with clients_lock:
                clients.append(client)

            thread = threading.Thread(
                target=handle_client,
                args=(client, address),
                daemon=True
            )
            thread.start()

    except KeyboardInterrupt:
        print("\nServer shutting down...")

    finally:
        with clients_lock:
            connected_clients = clients.copy()
            clients.clear()

        for client in connected_clients:
            client.close()

        server.close()


if __name__ == "__main__":
    start_server()