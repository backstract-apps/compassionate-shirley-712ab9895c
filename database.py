

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-2fa4e25903a64ff19d8b95e97913501f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzI3ODU5NTksInAiOnsicm9hIjp7Im5zIjpbIjAxOWNjMjQ2LWUzMDEtNzhiNy04MWFjLTc4NDA2NGQ3OTgwZCJdfSwicnciOnsibnMiOlsiMDE5Y2MyNDYtZTMwMS03OGI3LTgxYWMtNzg0MDY0ZDc5ODBkIl19fSwicmlkIjoiMzA3YjEwYjEtNjhlYi00MDYwLWFlNzktMWUwZjM5NzkxNTcyIn0.7CXG-5klz7Go85j5ps6D_h9md78QPSUMpgThnWNLRXNHKHxAW2xfAHYsEXnfi2qQJNj4QQgHtfx_gwz0IF5UCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

