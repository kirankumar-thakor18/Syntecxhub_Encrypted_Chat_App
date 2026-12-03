# Encrypted Chat App

**Developed as part of the Cybersecurity Internship at Syntecxhub.**

## Project Overview

Encrypted Chat App is a Python-based client-server application that allows multiple clients to communicate securely using AES encryption.

Messages are encrypted on the client side before being sent to the server. The server forwards encrypted messages to other connected clients without decrypting them.

## Features

- Client-server communication using TCP sockets
- AES-256 encryption using GCM mode
- Message integrity verification
- Random nonce generation for every message
- Multiple client support using multithreading
- Secure encrypted packet forwarding
- TCP message framing
- Basic activity logging
- Tampering detection

## Technologies Used

- Python 3
- TCP Sockets
- PyCryptodome
- AES-256-GCM
- Multithreading
- JSON
- Git and GitHub

## Project Structure

```text
Syntecxhub_Encrypted_Chat_App/
│
├── client/
│   └── client.py
│
├── server/
│   └── server.py
│
├── security/
│   ├── encryption.py
│   ├── key_exchange.py
│   └── network_utils.py
│
├── logs/
│
├── test_encryption.py
├── test_key.py
├── test_network.py
├── test_secure_packet.py
├── test_secure_tampering.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone [YOUR_GITHUB_REPOSITORY_URL](https://github.com/kirankumar-thakor18/Syntecxhub_Encrypted_Chat_App)
```

### 2. Open the Project Folder

```bash
cd Syntecxhub_Encrypted_Chat_App
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment (Windows)

```powershell
venv\Scripts\activate
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

## How to Run

### Step 1: Start the Server

Open the first terminal and run:

```bash
python server/server.py
```

### Step 2: Start the First Client

Open a second terminal and run:

```bash
python client/client.py
```

### Step 3: Start the Second Client

Open a third terminal and run:

```bash
python client/client.py
```

Now both clients can exchange encrypted messages through the server.

Type `/quit` to exit the chat.

## Security Implementation

- AES-256-GCM is used for message encryption.
- A random 12-byte nonce is generated for each encrypted message.
- Authentication tags are used to verify message integrity.
- A locally generated 32-byte pre-shared key is used.
- The server forwards encrypted packets without decrypting messages.
- Tampered messages are rejected during authentication verification.

## Testing

The project includes separate test files to verify:

- AES encryption and decryption
- Key generation and validation
- TCP packet communication
- Encrypted network packet handling
- Message tampering detection

## Important Security Note

This is an educational cybersecurity project developed for internship learning purposes.

The current implementation uses a locally generated pre-shared key. It does not implement a secure network key-exchange protocol. For communication across different machines, the same key must be securely provisioned to all clients.

This project is not intended for production use.

## Internship Information

**Organization:** Syntecxhub  
**Domain:** Cybersecurity  
**Project:** Encrypted Chat App  
**Project Type:** Python Client-Server Application

## Developer

**Kirankumar Thakor**
