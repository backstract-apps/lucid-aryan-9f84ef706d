

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-190782abaa324fe6bf2797b5fe5e9a0d-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzk1NzI4MzksInAiOnsicm9hIjp7Im5zIjpbIjAxOWU1NmNlLThhMDEtNzlmYS1hNjk4LTg2YWRlNTRlOGNhOCJdfSwicnciOnsibnMiOlsiMDE5ZTU2Y2UtOGEwMS03OWZhLWE2OTgtODZhZGU1NGU4Y2E4Il19fSwicmlkIjoiMmQ2YmQ2OTQtZDgyYS00YjUxLThhNzAtYmFjNjI5ZGFmOGExIn0.v9kcT_eFWxz67bH73xqt9Ky8VC4YMGmdMwmnfk49dssZJdXCERRpwMrCNvBOaV0zitieNOm3MNH6r05fE53sAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

