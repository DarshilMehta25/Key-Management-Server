import socket
import errno
import keyboard
import dbc
import threading
from _thread import start_new_thread
import pickle as p

lock = threading.Lock()

def handle_client(client):
    try:
        while True:
            raw_data = client.recv(1024)

            if not raw_data:
                break

            data = p.loads(raw_data)
            lock.acquire()
            auth = dbc.auth_user(data[0],data[1])

            if (auth != 1):
                print(f"Unauthorized access attempt by {data[0]}")
                client.send(b"Access Denied")
                client.close()
                return

            if(data[2] == 'S'):
                dbc.add_key(data[0], data[3], data[4])
                lock.release()
                client.send(b"Client Authenticated and Authorized as Sender, Key saved in DB")
                client.close()
                break

            elif (data[2] == 'R'):
                key = dbc.retrieve_key(data[3], data[0])
                lock.release()
                client.send(p.dumps(key))
                client.close()
                break

            else:
                client.send(b"Unauthorised User or Invalid Role")
                client.close()
                break
        
    except Exception as e:
        print(f"Error handling the client: {e}")

def create_server():
    try:
        server = socket.socket()
        print("Socket successfully created")
    except socket.error as err:
        print(f"Socket not created due to {err} error")

    port = 12122

    try:
        server.bind(('',port))
        print(f"Socket bound to port {port} successfully")
    except socket.error as err:
        if err.errno == errno.EADDRINUSE:
            print(f"Port {port} is already in use")

    server.listen(128)
    print(f"Socket listening to port {port} of localhost")
    
    return server


def main():
    server = create_server()
    server.settimeout(1.0)

    while True: 

        if keyboard.is_pressed('q'):
            print("Program Terminated")
            break

        try:
            client, addr = server.accept()   
            print (f"Accpted connection request from {addr} address")
            start_new_thread(handle_client,(client,))
        except socket.timeout:
            continue

    server.close()

if __name__ == "__main__":
    main()