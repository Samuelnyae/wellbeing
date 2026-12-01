"""Create the demo schema and seed it once on a new deployment."""
from __future__ import annotations

import os
from pathlib import Path

from app.config import load_settings
from app.infrastructure.persistence.connection import connect
from app.seed import seed


def main() -> None:
    settings = load_settings(os.environ)
    schema = Path(__file__).parent / "infrastructure" / "persistence" / "schema.sql"
    with connect(settings) as conn:
        exists = conn.execute("select to_regclass('public.organizations') as table_name").fetchone()
        if exists is not None and exists["table_name"] is None:
            conn.execute(schema.read_text(encoding="utf-8"))
        demo_password = seed(conn, reset=False)
    if demo_password is not None:
        print(f"Seeded. Demo password for every synthetic account: {demo_password}")


if __name__ == "__main__":
    main()
