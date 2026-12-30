import socket

HOST = "127.0.0.1"
PORT = 12345

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))
        print("Connected to Echo Server. Type 'exit' to quit.")

        while True:
            message = input("Enter message: ").strip()
            if not message:
                print("Please enter a non-empty message.")
                continue

            client.sendall(message.encode("utf-8"))

            data = client.recv(1024)
            if not data:
                print("Server closed the connection.")
                break

            reply = data.decode("utf-8", errors="replace")
            print("Echo from Server:", reply)

            if message.lower() == "exit":
                break
except ConnectionRefusedError:
    print("Could not connect. Start echo_server.py first.")
finally:
    print("Client disconnected.")