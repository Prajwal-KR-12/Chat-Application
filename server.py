import socket
import threading

# Server configuration
HOST = '127.0.0.1'  # Localhost
PORT = 12345

# List to keep track of connected clients
clients = []
nicknames = []

# Function to broadcast messages to all clients
def broadcast(message, _client):
    for client in clients:
        if client != _client:
            try:
                client.send(message)
            except:
                # Remove the client if sending fails
                index = clients.index(client)
                clients.remove(client)
                nickname = nicknames[index]
                nicknames.remove(nickname)
                broadcast(f'{nickname} left the chat!'.encode('utf-8'), client)
                break

# Function to handle individual clients
def handle_client(client):
    while True:
        try:
            # Receive message from a client
            message = client.recv(1024)
            if not message:
                # If no message, client is disconnected
                index = clients.index(client)
                clients.remove(client)
                nickname = nicknames[index]
                nicknames.remove(nickname)
                broadcast(f'{nickname} left the chat!'.encode('utf-8'), client)
                break
            broadcast(message, client)
        except:
            # Handle client disconnection
            index = clients.index(client)
            clients.remove(client)
            nickname = nicknames[index]
            nicknames.remove(nickname)
            broadcast(f'{nickname} left the chat!'.encode('utf-8'), client)
            break

# Main function to start the server
def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"Server started on {HOST}:{PORT}")

    while True:
        # Accept a new client connection
        client, address = server.accept()
        print(f"Connected with {str(address)}")

        # Request and store nickname
        client.send('NICK'.encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')
        nicknames.append(nickname)
        clients.append(client)

        # Print and broadcast nickname
        print(f"Nickname of the client is {nickname}")
        broadcast(f"{nickname} joined the chat!".encode('utf-8'), client)
        client.send('Connected to the server!'.encode('utf-8'))

        # Start a new thread to handle the client
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

if __name__ == "__main__":
    start_server()
