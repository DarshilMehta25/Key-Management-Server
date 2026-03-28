import socket
import random
import sys
import pickle as p

def encrypt(plaintext: str):
    alphabets = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

    key = random.randint(1,25)

    ciphertext = ""
    
    for char in plaintext:

        if char.lower() not in alphabets:
            ciphertext += char
            continue

        ciphered_letter = alphabets[(alphabets.index(char)+key)%26]

        if char.isupper():
            ciphertext += ciphered_letter.upper()

        else:
            ciphertext += ciphered_letter.lower()

    return ciphertext,key

def make_socket():
    try:
        sender = socket.socket()
        print("Socket successfully created")
    except socket.error as err:
        sys.exit(f"Socket not created due to {err} error")
    
    return sender

def connect_server(port: int):

    sender = make_socket()
    try:
        sender.connect(('127.0.0.1',port))
        print("Socket connected server successfully")
    except socket.error as err:
        sys.exit(f"Unable to connect to server with port no {port}")
    
    return sender

def connect_receiver(port: int):

    sender = make_socket()

    try:
        sender.connect(('127.0.0.1',port))
        print("Socket connected to receiver successfully")      
    except socket.error as err:
        sys.exit(f"Unable to connect to receiver with port no {port}")  

    return sender


def main():
    name = input("Enter the name: ").capitalize()
    pw = input("Enter the password: ")

    text = input("Enter the string to encrypt: ")
    ciphertext = encrypt(text)

    rcvr = input("Enter the receiver's name: ").capitalize()
    connection1 = connect_server(12122)

    data1 =(name, pw, 'S', rcvr, ciphertext[1])
    data_bytes = p.dumps(data1)
    connection1.send(data_bytes)
    connection1.close()

    connection2 = connect_receiver(12121)

    data2 = (name, ciphertext[0])
    data_bytes = p.dumps(data2)
    connection2.send(data_bytes)
    connection2.close()

if __name__ == "__main__":
    main()