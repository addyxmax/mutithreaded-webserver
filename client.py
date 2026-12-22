import socket
import time

def main():
    HOST = "127.0.0.1"
    PORT = 50000


    
    message = "This is the end"
    while True:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((HOST, PORT))
        client.sendall(message.encode())
    
        received_data = client.recv(1024)
        print(f"Echo: {received_data.decode('utf-8')}")

        time.sleep(1)
        client.shutdown(socket.SHUT_RDWR)
        client.close()

if __name__ == "__main__":
    main()

