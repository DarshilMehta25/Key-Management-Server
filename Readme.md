This README provides an overview of the Out-of-Band (OOB) Key Management System (KMS) implemented across three primary modules: the Server, the Sender, and the Receiver.

---

# Out-of-Band Key Management System (KMS)

This project implements a secure message transmission system where the encryption key and the ciphertext travel over separate network paths (bands) to prevent interception.

## 🛠 System Architecture

The system consists of three distinct components:

1.  **Key Management Server (`server.py`)**: Acts as a trusted third party. It authenticates users, stores encryption keys sent by the sender, and distributes them to authorized receivers.
2.  **Sender (`sender.py`)**: Generates a random Caesar cipher key, encrypts a plaintext message, and distributes the components.
3.  **Receiver (`receiver.py`)**: Listens for incoming encrypted messages and communicates with the Server to pull the necessary decryption key.

## 🚀 How It Works

1.  **Key Generation**: The Sender generates a random key and encrypts the plaintext.
2.  **Key Deposit**: The Sender authenticates with the Server and uploads the key along with the intended receiver's name.
3.  **Data Transmission**: The Sender connects directly to the Receiver to send the ciphertext and the sender's identity.
4.  **Key Retrieval**: The Receiver, upon getting the ciphertext, authenticates with the Server to "pull" the specific key associated with that sender.
5.  **Decryption**: The Receiver uses the retrieved key to revert the ciphertext to plaintext.

## 📋 Prerequisites

* **Python 3.x**
* **Custom Module**: A `dbc.py` file is required by the server to handle database operations (`auth_user`, `add_key`, `retrieve_key`).
* **Libraries**:
    * `socket`, `threading`, `pickle` (Standard Library)
    * `keyboard` (Used by the server for graceful termination)

## 🔧 Configuration

**To run these on different machines, update the IP addresses in the `connect_server` and `connect_receiver` functions**:

* **Server Port**: `12122`
* **Receiver Port**: `12121`

## 🚦 Execution Order

For the system to function correctly, start the components in this specific order:

1.  **Run the Server**: 
    ```bash
    python server.py
    ```
    *The server will wait for authentication and key requests.*

2.  **Run the Receiver**: 
    ```bash
    python receiver.py
    ```
    *The receiver will wait for a connection from a sender.*

3.  **Run the Sender**: 
    ```bash
    python sender.py
    ```
    *Follow the prompts to encrypt and send your message.*

## 🔒 Security Features

* **Authentication**: The server validates the credentials of both the sender and the receiver before processing any key operations.
* **Concurrency**: The server utilizes threading to handle multiple concurrent client requests safely.
* **Serialization**: Data is serialized using `pickle` for efficient transmission of complex tuples across the network.

---