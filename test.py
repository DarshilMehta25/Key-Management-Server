import dbc

connection = dbc.make_conn() #connection to DB server
cursor = connection.cursor() #cursor for executing queries


query = """""" #Write your query here

try:
    cursor.execute(query) #copy this command and paste in next line for executing multiple queries
except Exception as e:
    print(f"Unable to execute the above queries due to following error: {e}")

try:
    connection.commit()
except Exception as e:
    print(f"Unable to commit changes due to error: {e}")

finally:
    connection.close()