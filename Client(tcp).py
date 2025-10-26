import socket

def tcp_client():
    SERVER_IP = "127.0.0.1"
    SERVER_PORT = 13000
    BUFFER_SIZE = 1024

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((SERVER_IP, SERVER_PORT))
        message = input("Enter message to send to server: ")

        client_socket.sendall(message.encode())

        data = client_socket.recv(BUFFER_SIZE)
        print("Received echo from server:", data.decode())

    except ConnectionRefusedError:
        print("Connection failed. Is the server running?")
    except KeyboardInterrupt:
        print("\nClient stopped by user.")
    finally:
        client_socket.close()
        print("Client socket closed.")

if __name__ == "__main__":
    tcp_client()
