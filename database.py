import mysql.connector

db = mysql.connector.connect(
    host='localhost',
    user='root',
    password='maneesh',
    database='personal_records'
)

cursor = db.cursor() 
