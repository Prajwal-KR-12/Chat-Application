# Simple Command-Line Chat Application

This project is a command-line chat application built with Python. It allows multiple clients to connect to a central server and exchange messages in real-time.

## Technical Overview

The application follows a client-server architecture and leverages Python's standard `socket` and `threading` libraries for network communication and concurrency.

### Core Technologies

*   **Python:** The programming language used for both the client and server.
*   **`socket` module:** Provides low-level networking capabilities, enabling communication over TCP/IP.
*   **`threading` module:** Used to handle multiple client connections concurrently on the server without blocking the main thread.

### Network Communication: TCP/IP

The application uses the **Transmission Control Protocol (TCP)** for reliable, connection-oriented communication between the server and the clients.

*   **Socket Configuration:** The sockets are created with `socket.AF_INET` and `socket.SOCK_STREAM`.
    *   `socket.AF_INET`: Specifies the address family for IPv4.
    *   `socket.SOCK_STREAM`: Designates the socket type for TCP, which ensures that data is delivered in order and without errors.

---

## How It Works

### Server (`server.py`)

The server is the central hub that manages all connected clients and facilitates message broadcasting.

1.  **Initialization:**
    *   A TCP socket is created and bound to a specific `HOST` (`127.0.0.1` or localhost) and `PORT` (`12345`).
    *   `server.listen()` puts the server in a listening state, waiting for client connections.

2.  **Accepting Clients:**
    *   The server enters an infinite `while True` loop to continuously accept new connections.
    *   `server.accept()` blocks execution until a client connects, at which point it returns a new `socket` object for the client and the client's address.

3.  **Concurrency with `threading`:**
    *   For each accepted client, the server spawns a new `threading.Thread`. The `handle_client` function is the target for this thread.
    *   This allows the server to handle multiple clients simultaneously. Each thread manages the communication for a single client, preventing one client from blocking others.

4.  **Client and Nickname Management:**
    *   Upon connection, the server sends a `'NICK'` prompt to the client.
    *   It then receives the client's chosen nickname.
    *   The client's socket object and nickname are stored in global lists (`clients` and `nicknames`).

5.  **Broadcasting Messages:**
    *   The `broadcast()` function iterates through the `clients` list and sends an incoming message to every client *except* the original sender.
    *   This ensures all participants in the chat receive the messages.

6.  **Handling Disconnections:**
    *   If `client.recv()` returns an empty message or a `socket.error` occurs, the server assumes the client has disconnected.
    *   The disconnected client's socket and nickname are removed from the lists, and a "left the chat" message is broadcast to the remaining clients.

### Client (`client.py`)

The client script connects to the server, sends user messages, and displays messages received from the server.

1.  **Connection to Server:**
    *   A TCP socket is created.
    *   `client.connect(('127.0.0.1', 12345))` establishes a TCP connection to the server's listening address and port.

2.  **Nickname Setup:**
    *   The user is prompted to enter a nickname.
    *   When the client receives the `'NICK'` prompt from the server, it sends the chosen nickname.

3.  **Parallel Sending and Receiving:**
    *   To prevent the user from being blocked while waiting for messages (and vice versa), the client uses two threads:
        *   **`receive_thread`:** Runs the `receive` function, which is in an infinite loop, constantly waiting to receive data from the server with `client.recv()`. Any message received is printed to the console.
        *   **`write_thread`:** Runs the `write` function, which waits for the user to type a message (`input()`). When the user hits Enter, the message is formatted and sent to the server using `client.send()`.

---

## How to Run

### 1. Start the Server

Open a terminal and run the `server.py` script:

```bash
python server.py
```
The server will start and listen for incoming connections on `localhost` at port `12345`.

### 2. Connect Clients

Open a new terminal for each client you want to connect. Run the `client.py` script:

```bash
python client.py
```
You will be prompted to choose a nickname. After entering a nickname, you can send and receive messages.