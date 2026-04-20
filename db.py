from contextlib import contextmanager
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import Boolean, Column, Integer, String, Text, create_engine

engine = create_engine("sqlite:///ttc.db")
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


class SystemPrompt(Base):
    __tablename__ = "SYSTEM_PROMPTS"

    id = Column(Integer, primary_key=True, autoincrement=True)
    content = Column(Text, nullable=False)
    enabled = Column(Boolean, nullable=False, default=True)

    def __repr__(self) -> str:
        preview = self.content[:40].replace("\n", " ")
        return (
            f"<SystemPrompt id={self.id} enabled={self.enabled} content='{preview}...'>"
        )


class Message(Base):
    __tablename__ = "MESSAGES"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String, nullable=False)
    role = Column(String, nullable=False)
    message = Column(Text, nullable=False)

    def __repr__(self) -> str:
        preview = self.message[:40].replace("\n", " ")
        return f"<Message id={self.id} user_id={self.user_id} role={self.role} message='{preview}'>"
        

def init_db() -> None:
    Base.metadata.create_all(engine)


@contextmanager
def get_session():
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
