import socket
import threading
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("0.0.0.0",5000))
server.listen()
print("Server is Waiting...")
connection, address=server.accept()
print("connected by: ", address)
def rec_mes():
    while(True):
        data=connection.recv(1024)
        if not data:
            break
        print("\nClient: ", data.decode())
thread=threading.Thread(target=rec_mes)
thread.start()
while(True):
    message=input("\nServer: ")
    connection.send(message.encode())
