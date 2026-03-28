import socket
import errno
import sys
import pickle as p

def connect_server(port: int):
    try:
        client_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_sock.connect(('127.0.0.1', port))
        print("Connected to Key Server successfully")
        return client_sock
    except socket.error as err:
        sys.exit(f"Unable to connect to server: {err}")

def get_key(name, pw ,sender_name): 

    server = connect_server(12122)

    data = (name, pw, 'R', sender_name)
    data_bytes = p.dumps(data)
    server.send(data_bytes)
    raw_key = server.recv(1024)
    try:
        key = p.loads(raw_key) 
    except:
        key = int(raw_key.decode()) 
    server.close()
    return key

def handle_sender(sender: socket,name: str, pw: str):

    raw_data = sender.recv(4096)
    unpacked_data = p.loads(raw_data)
 
    sender_name, ciphertext = unpacked_data

    key = get_key(name, pw, sender_name)
    plaintext = decrypt(ciphertext, key)
    
    return plaintext

def create_socket(port: int):

    try:
        rcvr = socket.socket()
        print("Socket successfully created")
    except socket.error as err:
        print(f"Socket not created due to {err} error")

    try:
        rcvr.bind(('',port))
        print(f"Socket bound to port {port} successfully")
    except socket.error as err:
        if err.errno == errno.EADDRINUSE:
            sys.exit(f"Port {port} is already in use")
    
    rcvr.listen(128)

    return rcvr


def decrypt(ciphertext: str, key: int):
    alphabets = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

    plaintext = ""
    
    for char in ciphertext:

        if char.lower() not in alphabets:
            plaintext += char
            continue

        ciphered_letter = alphabets[(alphabets.index(char)-key)%26]

        if char.isupper():
            plaintext += ciphered_letter.upper()

        else:
            plaintext += ciphered_letter.lower()

    return plaintext


def main():
    name = input("Enter the name: ").capitalize()
    pw = input("Enter the password: ")

    receiver = create_socket(12121)

    while True:
        sender, addr = receiver.accept()
        plaintext = handle_sender(sender, name, pw)
        print(plaintext)
        sender.close()
        
    receiver.close()

if __name__ == "__main__":
    main()
