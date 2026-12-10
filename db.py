import pymysql

def connect_to_db():
    connection = pymysql.connect(
        host='localhost',
        user = 'root',
        password='123456',
        database='weather forecast',
        port=8888,
    )
    return connection