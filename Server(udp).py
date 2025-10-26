import socket

def udp_server():
    SERVER_IP = "10.0.0.137"
    SERVER_PORT = 12000
    BUFFER_SIZE = 1024

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((SERVER_IP, SERVER_PORT))

    print(f"UDP Server running on {SERVER_IP}:{SERVER_PORT}")

    try:
        while True:
            data, client_address = server_socket.recvfrom(BUFFER_SIZE)
            print(f"Received from {client_address}: {data.decode()}")

            server_socket.sendto(data, client_address)
            print(f"Echoed back to {client_address}")
    except KeyboardInterrupt:
        print("\nServer stopped by user.")
    finally:
        server_socket.close()
        print("Server socket closed.")

if __name__ == "__main__":
    udp_server()
