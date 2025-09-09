import os
import threading
import duckdb

DB_PATH = os.environ.get("DUCKDB_PATH", "data/app.duckdb")

# Conexão global e 1 lock de escrita (duckdb é single-writer).
_con = None
_write_lock = threading.Lock()

def get_con():
    global _con
    if _con is None:
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
        _con = duckdb.connect(DB_PATH)
        _con.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id     BIGINT PRIMARY KEY,
            name   VARCHAR,
            price  DOUBLE,
            tags   VARCHAR   -- JSON string p/ simplificar
        )
        """)
    return _con

def with_write_lock(fn, *args, **kwargs):
    with _write_lock:
        return fn(*args, **kwargs)
