import sqlite3
import sys

def make_conn():
    try:
        conn = sqlite3.connect("KMS.db")
        print("Connected successfully to KMS_DB")
    except sqlite3.ConnectionError as err:
        print(f"Unable to connect to Database due to {err}")
        return None

    return conn

def make_table():
    connection = make_conn()
    cursor = connection.cursor()

    cursor.execute("""DROP TABLE IF EXISTS Users;""")
    cursor.execute("""DROP TABLE IF EXISTS KEY;""")

    try:
        cursor.execute("""CREATE TABLE Users(UserName Varchar(255) NOT NULL, Password Varchar(255) NOT NULL);""")
        cursor.execute("""CREATE TABLE KEY(Sender Varchar(255) NOT NULL, Receiver Varchar(255) NOT NULL, KeyValue INT NOT NULL Check(KeyValue > 0 AND KeyValue < 26));""")
        print("All queries executed successfully")
    except sqlite3.OperationalError as err:
        print(f"Unable to execute queries due to {err}")
    
    connection.commit()
    connection.close()
    print("Closed connection to the DB successfully")

def auth_user(name, password):

    print("Authentication User....")
    connection = make_conn()

    if(connection != None):
        cursor = connection.cursor()
        cursor.execute(f"SELECT Password FROM Users WHERE UserName = ?;", (name,))
        result = cursor.fetchone()

        if(result != None  and result[0] == password):
            print("User Authenticated")
            connection.close()
            return 1
        
        elif(result == None):
            connection.close()
            sys.exit("User Does Not Exist")
            return 0
        
        else:
            connection.close()
            sys.exit("User Not Authenticated, Invalid Password")
            return 0
        
    else:
        sys.exit("Database Connection Error")
        return -1

def add_key(sender: str, receiver: str, key: int):
    connection = make_conn()
    cursor = connection.cursor()

    cursor.execute("""SELECT 1 FROM KEY WHERE EXISTS (SELECT * FROM KEY WHERE Sender = ? AND Receiver = ?)""",(sender,receiver))
    exists = cursor.fetchone()

    if exists:
        cursor.execute("""UPDATE KEY SET KeyValue = ? WHERE Sender = ? AND Receiver = ?""",(key,sender,receiver))
    else:
        cursor.execute("""INSERT INTO KEY VALUES (?,?,?)""",(sender,receiver,key))

    connection.commit()
    connection.close()

def retrieve_key(sender:str, receiver:str) -> int|None:
    connection = make_conn()
    cursor = connection.cursor()

    cursor.execute("""SELECT KeyValue FROM KEY WHERE EXISTS (SELECT * FROM KEY WHERE Sender = ? AND Receiver = ?)""",(sender, receiver))
    exists = cursor.fetchone()

    if exists:
        cursor.execute("""SELECT KeyValue FROM KEY WHERE SENDER = ? AND RECEIVER = ?""", (sender, receiver))
        key = cursor.fetchone()
        return key[0]
    
    else:
        print("Entry does not exists")
        return None 

def main():
    if __name__ == "__main__":
        make_table()

main()