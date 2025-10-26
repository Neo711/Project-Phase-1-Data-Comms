import socket

def udp_client():
    SERVER_IP = "10.0.0.137"
    SERVER_PORT = 12000
    BUFFER_SIZE = 1024

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    client_socket.settimeout(5) 

    try:
        message = input("Enter message to send to server: ")

        client_socket.sendto(message.encode(), (SERVER_IP, SERVER_PORT))

        data, _ = client_socket.recvfrom(BUFFER_SIZE)
        print("Received echo from server:", data.decode())

    except socket.timeout:
        print("Request timed out.")
    except KeyboardInterrupt:
        print("\nClient stopped by user.")
    finally:
        client_socket.close()
        print("Client socket closed.")

if __name__ == "__main__":
    udp_client()
