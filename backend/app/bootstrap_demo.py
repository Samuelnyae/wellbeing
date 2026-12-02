"""Create the demo schema and seed it once on a new deployment."""
from __future__ import annotations

import os
from pathlib import Path

from app.config import Settings, load_settings
from app.infrastructure.persistence.connection import connect
from app.seed import seed

DEMO_PASSWORD = "demo-password-123"


def bootstrap(settings: Settings) -> str | None:
    """Create the demo schema and seed once; safe to call on each API startup."""
    schema = Path(__file__).parent / "infrastructure" / "persistence" / "schema.sql"
    with connect(settings) as conn:
        conn.execute(schema.read_text(encoding="utf-8"))
        return seed(conn, reset=False, demo_password=DEMO_PASSWORD)


def main() -> None:
    demo_password = bootstrap(load_settings(os.environ))
    if demo_password is not None:
        print(f"Seeded. Demo password for every synthetic account: {demo_password}")


if __name__ == "__main__":
    main()
