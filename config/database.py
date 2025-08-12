from mongoengine import connect


def db_connect():
    connect(host='mongodb://localhost:27017/',db="Email",alias="default")
    print("database connected")