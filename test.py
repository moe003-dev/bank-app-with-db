import mysql.connector as sql

conn = sql.connect(
    host = "localhost",
    user = "root",
    password = "",
    port = 3306
)

cursor = conn.cursor()
cursor.execute("SHOW DATABASES")
print(cursor.fetchall())
cursor.execute("DROP DATABASE wanda")
print(cursor.fetchall())

# queries can be categorized into:
# DDL (Data Definition Language)
# Defines or changes the structure of the database: databases, tables, columns, indexes.(CREATE, ALTER, DROP)

#DML (Data Manipulation Language)
# Works with the data stored inside tables: adding, changing, removing, and retrieving rows.(INSERT, UPDATE, DELETE)
 
#DCL (Data Control Language)
# Controls access and permissions, deciding who can do what. (SELECT)
