from mongoengine import Document,StringField

class negative(Document):
    email=StringField()
    meta={
        "collection":"negative",
        "db_alias":"default"
    }