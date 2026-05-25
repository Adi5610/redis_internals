import socket
import threading


HOST = '127.0.0.1'  #localhost
PORT = 6379

def handle_client(client_conn, addr):
    print("Connected by", addr)
    while True:

        message = client_conn.recv(1024)
        print(f"{addr}: {message}")

        if not message:
            break

        client_conn.sendall(message)

    client_conn.close()
    print("Disconnected by", addr)


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))

print("starting TCP server")
server.listen(2)




while True:
    client_conn, client_addr = server.accept()
    thread = threading.Thread(
        target=handle_client, args=(client_conn, client_addr)
    )
    thread.start()








