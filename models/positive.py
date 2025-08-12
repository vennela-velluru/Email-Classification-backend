from mongoengine import Document,StringField

class positive(Document):
    email=StringField()
    meta={
        "collection":"positive",
        "db_alias":"default"
    }