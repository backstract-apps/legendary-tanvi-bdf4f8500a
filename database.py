

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-15300624b6eb47a5b0db4f77643e7470-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYzMjAxMDEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ5NGVkLWI0MDEtNzA4ZS05N2Q1LTBlMmFhYzY0ZDYwNCJdfSwicnciOnsibnMiOlsiMDE5ZDk0ZWQtYjQwMS03MDhlLTk3ZDUtMGUyYWFjNjRkNjA0Il19fSwicmlkIjoiM2QzZGJlMmEtMGI0My00MTMyLWFlNTktYzNjYzUzN2VjZGRmIn0.rf1zTzg1fU5Xp8Dm0Z8xI6kr9AI6rNB-RgYOaN5961tv8-2HaVKm6DCYQVbYjEM14zLczd0NikdpgVOFdc2oAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

