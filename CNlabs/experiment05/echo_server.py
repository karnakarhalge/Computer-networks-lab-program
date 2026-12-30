import socket

HOST = "127.0.0.1"
PORT = 12345

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# Allows immediate reuse of the port after restarting the server
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

try:
    server.bind((HOST, PORT))
    server.listen(1)
    print(f"Echo Server is waiting for connection on {HOST}:{PORT}...")

    conn, addr = server.accept()
    print("Connected by:", addr)

    with conn:
        while True:
            data = conn.recv(1024)
            if not data:
                break

            message = data.decode("utf-8", errors="replace").strip()
            print("Client:", message)

            conn.sendall(data)

            if message.lower() == "exit":
                break
except KeyboardInterrupt:
    print("\nServer interrupted by user.")
finally:
    server.close()
    print("Server closed.")