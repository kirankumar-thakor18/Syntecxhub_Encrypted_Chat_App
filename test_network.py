import socket
import threading

from security.network_utils import send_packet, receive_packet

sender, receiver = socket.socketpair()

message = b"Hello, Secure Chat!"


def send_message():
    send_packet(sender, message)


thread = threading.Thread(target=send_message)
thread.start()

received = receive_packet(receiver)

thread.join()

print("Sent:", message.decode())
print("Received:", received.decode())

if received == message:
    print("SUCCESS: TCP framing working!")
else:
    print("FAILED: Message mismatch!")

sender.close()
receiver.close()
