"""Count the SQL statements a block of test code sends (query-budget tests)."""
from contextlib import contextmanager

import sqlalchemy as sa

from app import db


@contextmanager
def count_statements():
    """Yield a list that gains one entry per statement executed in the block."""
    statements = []

    def record(conn, cursor, statement, parameters, context, executemany):
        statements.append(statement)

    sa.event.listen(db.engine, "before_cursor_execute", record)
    try:
        yield statements
    finally:
        sa.event.remove(db.engine, "before_cursor_execute", record)
