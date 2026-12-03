
import struct


def recv_exact(sock, size):
    data = b""

    while len(data) < size:
        chunk = sock.recv(size - len(data))

        if not chunk:
            raise ConnectionError("Connection closed")

        data += chunk

    return data


def send_packet(sock, data):
    header = struct.pack("!I", len(data))
    sock.sendall(header + data)


def receive_packet(sock):
    header = recv_exact(sock, 4)
    message_length = struct.unpack("!I", header)[0]

    if message_length > 1_000_000:
        raise ValueError("Message is too large")

    return recv_exact(sock, message_length)
