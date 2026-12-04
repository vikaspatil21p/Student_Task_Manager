import mysql.connector

def get_db_connection():
        
    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="3pi9gWcjZp4tvr6.root",
        password="8pGDZ55thgqfT2zf",
        database="student_task_manager1",
        port= 4000
    )
    return connection
