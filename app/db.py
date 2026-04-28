"""
SQLite persistence using SQLAlchemy for analyzed content and chain anchors.
"""
"""
SQLite database for storing anonymization and blockchain records.
"""

import os
from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker

# =========================
# 📂 Database Setup
# =========================
DB_PATH = os.path.join(os.path.dirname(__file__), "privloc.db")

ENGINE = create_engine(
    f"sqlite:///{DB_PATH}",
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=ENGINE)
Base = declarative_base()


# =========================
# 📊 Anonymization Record
# =========================
class AnonymizationRecord(Base):
    __tablename__ = "anonymization"

    id = Column(Integer, primary_key=True, index=True)
    noise_level = Column(String)
    avg_shift = Column(Float)
    max_shift = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)


# =========================
# 🔗 Blockchain Record
# =========================
class ChainRecord(Base):
    __tablename__ = "chain"

    id = Column(Integer, primary_key=True, index=True)
    block_index = Column(Integer)
    block_hash = Column(String)
    previous_hash = Column(String)
    data_hash = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)


# =========================
# 🚀 Initialize DB
# =========================
def init_db():
    Base.metadata.create_all(bind=ENGINE)


# =========================
# 💾 Save Anonymization
# =========================
def save_anonymization(session, noise, avg_shift, max_shift):
    record = AnonymizationRecord(
        noise_level=noise,
        avg_shift=avg_shift,
        max_shift=max_shift
    )
    session.add(record)
    session.commit()
    session.refresh(record)
    return record


# =========================
# 💾 Save Blockchain
# =========================
def save_chain(session, block):
    record = ChainRecord(
        block_index=block.index,
        block_hash=block.hash,
        previous_hash=block.previous_hash,
        data_hash=block.data_hash
    )
    session.add(record)
    session.commit()
    session.refresh(record)
    return record
# import os
# from datetime import datetime
# from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, JSON
# from sqlalchemy.ext.declarative import declarative_base
# from sqlalchemy.orm import sessionmaker

# DB_PATH = os.path.join(os.path.dirname(__file__), "app.db")
# ENGINE = create_engine(f"sqlite:///{DB_PATH}", connect_args={"check_same_thread": False})
# SessionLocal = sessionmaker(bind=ENGINE)
# Base = declarative_base()


# class ContentRecord(Base):
#     __tablename__ = "contents"
#     id = Column(Integer, primary_key=True, index=True)
#     text = Column(String, nullable=False)
#     source = Column(String, nullable=True)
#     prediction = Column(String, nullable=False)
#     probabilities = Column(JSON)
#     content_hash = Column(String, nullable=False, index=True)
#     timestamp = Column(DateTime, default=datetime.utcnow)


# class ChainRecord(Base):
#     __tablename__ = "chain"
#     id = Column(Integer, primary_key=True, index=True)
#     block_index = Column(Integer, nullable=False)
#     block_hash = Column(String, nullable=False)
#     previous_hash = Column(String, nullable=True)
#     data_hash = Column(String, nullable=False)
#     timestamp = Column(DateTime, default=datetime.utcnow)


# def init_db():
#     Base.metadata.create_all(bind=ENGINE)


# def save_content(session, text: str, source: str, prediction: str, probabilities: dict, content_hash: str):
#     r = ContentRecord(
#         text=text,
#         source=source,
#         prediction=prediction,
#         probabilities=probabilities,
#         content_hash=content_hash
#     )
#     session.add(r)
#     session.commit()
#     session.refresh(r)
#     return r


# def save_chain(session, block):
#     cr = ChainRecord(
#         block_index=block.index,
#         block_hash=block.hash,
#         previous_hash=block.previous_hash,
#         data_hash=block.data_hash
#     )
#     session.add(cr)
#     session.commit()
#     session.refresh(cr)
#     return cr