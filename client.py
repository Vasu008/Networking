import socket
import threading
client=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("<Your server_IP>", 5000))
def recieve_messasge():
    while(True):
        data=client.recv(1024)
        if not data:
            break
        print("\nServer: ",data.decode())
thread=threading.Thread(target=recieve_messasge)
thread.start()
while(True):
    message=input("You: ")
    client.send(message.encode())
