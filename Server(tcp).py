import socket

def tcp_server():
    SERVER_IP = "127.0.0.1"
    SERVER_PORT = 13000
    BUFFER_SIZE = 1024

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((SERVER_IP, SERVER_PORT))
    server_socket.listen(1)

    print(f"TCP Server listening on {SERVER_IP}:{SERVER_PORT}")

    try:
        while True:
            conn, addr = server_socket.accept()
            print(f"Connected by {addr}")

            while True:
                data = conn.recv(BUFFER_SIZE)
                if not data:
                    break
                print(f"Received: {data.decode()}")

                conn.sendall(data)
                print("Echoed back to client.")

            conn.close()
            print("Connection closed.")
    except KeyboardInterrupt:
        print("\nServer stopped by user.")
    finally:
        server_socket.close()
        print("Server socket closed.")

if __name__ == "__main__":
    tcp_server()
