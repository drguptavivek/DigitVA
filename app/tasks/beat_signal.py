"""Signal for sqlalchemy_celery_beat that the periodic-task rows changed.

Kept free of app imports so every task module (and beat_schedule, which
imports several of them) can use it without an import cycle.
"""

import sqlalchemy as sa


def signal_beat_schedule_changed(conn) -> None:
    """Bump ``last_update`` of row id=1 in ``celery_periodictaskchanged``.

    DatabaseScheduler.schedule_changed reads only id=1 (``Changes.get(1)``);
    a new sequence row is never seen, so a schedule seeded after beat loaded
    would not be picked up. Runs on the caller's connection/transaction.
    """
    conn.execute(sa.text(
        "INSERT INTO public.celery_periodictaskchanged (id, last_update) "
        "VALUES (1, NOW()) "
        "ON CONFLICT (id) DO UPDATE SET last_update = EXCLUDED.last_update"
    ))
