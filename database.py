

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-ab5e0e98fed3439b940aa5265b31dc44-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYzMTkwMTgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ5NGRkLTJkMDEtNzJkMi1iYzdlLTc5MDg3NTE5OWEwMiJdfSwicnciOnsibnMiOlsiMDE5ZDk0ZGQtMmQwMS03MmQyLWJjN2UtNzkwODc1MTk5YTAyIl19fSwicmlkIjoiNDgwM2VkNDMtOTdmOS00MTVjLWIyMDItMTFkNmVjNWVkYzhlIn0.VnzFlKqLfGChr3EBtaljOTHRpXaxxa3LWKq4ePkMpOTQdBsyz3dHgi3YDjf7niANpUckzRVzgpNOwmWrZAUzCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

