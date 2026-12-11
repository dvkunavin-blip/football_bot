from datetime import datetime
from peewee import Model, SqliteDatabase, IntegerField, CharField, DateTimeField

db = SqliteDatabase('history.db')

class BaseModel(Model):
    class Meta:
        database = db

class SearchHistory(BaseModel):
    user_id = IntegerField()
    command = CharField()
    query = CharField()
    created_at = DateTimeField(default=datetime.now)

def init_db() -> None:
    db.connect(reuse_if_open=True)
    db.create_tables([SearchHistory])