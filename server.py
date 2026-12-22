import socket

def main():
    HOST = "127.0.0.1"
    PORT = 50000

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)    
    
    server.bind((HOST, PORT))

    server.listen(1)
    print(f"Server is running {HOST}:{PORT}")

    
    while True:
        conn, addr = server.accept()
        print(f"Client connected from: {addr}")

        # client se data receive hua
        data = conn.recv(1024)
        print(data.decode('utf-8'))
        # send data back to client
        conn.sendall(data) 
        conn.close()
    
if __name__ == "__main__":
    main()

