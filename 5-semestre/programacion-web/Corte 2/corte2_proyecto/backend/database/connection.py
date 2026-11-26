"""
database/connection.py
Conexión singleton a MongoDB.
"""

from pymongo import MongoClient
from pymongo.database import Database

MONGO_URI = "mongodb://localhost:27017"
MONGO_DB  = "corte2_db"

_client: MongoClient | None = None


def get_db() -> Database:
    global _client
    if _client is None:
        _client = MongoClient(MONGO_URI)
    return _client[MONGO_DB]
