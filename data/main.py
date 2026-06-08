import mysql.connector
import pandas as pd
import os
import sys
import csv

db_user = os.environ.get("DB_USER")
db_pass = os.environ.get("DB_PASS")


if (db_user == None or db_pass == None) :
    print("Set up DB_USER and DB_PASS in env vars")
    sys.exit(1)

if (len(sys.argv) < 3):
    print("Usage: python main.py {path_to_csv} {path_to_sql_insert}")
    sys.exit(1)


csv_file_path = sys.argv[1]
insert_template = sys.argv[2]

print(f"Importing {csv_file_path} using {insert_template}")
with open(insert_template) as file:
    query = file.read()

print("Using SQL insert statement:")
print(query)
connection = None

try:
    print("Connecting")
    connection = mysql.connector.connect(
        host="localhost",
        database='bvari_db',
        user=db_user,
        password=db_pass
    )

    cursor = connection.cursor()
    with open(csv_file_path) as csv_file:
        csv_reader = csv.reader(csv_file)
        row_number = 0
        for row in csv_reader:
            row_number += 1
            if (row_number != 1):
                cursor.execute(query, row)

    
    print(f"Inserted {row_number-1} rows")
    connection.commit()
    cursor.close()
finally:
    if (connection and connection.is_connected):
        connection.close()
        print("Closing connection")


print("Done")