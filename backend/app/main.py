"""Application factory. Every collaborator is injected so tests control the DB, clock and secrets."""
import secrets
from collections.abc import Callable, Sequence
from datetime import datetime

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.infrastructure.persistence.connection import DictConnection
from app.infrastructure.security.passwords import hash_password
from app.infrastructure.security.tokens import TokenService
from app.presentation.errors import install_exception_handlers
from app.presentation.routes import router


def create_app(
    *,
    connection_factory: Callable[[], DictConnection],
    token_service: TokenService,
    clock: Callable[[], datetime],
    reporting_month_start: datetime,
    allowed_origins: Sequence[str] = (),
) -> FastAPI:
    if reporting_month_start.tzinfo is None:
        raise ValueError("reporting_month_start must be timezone-aware")
    app = FastAPI(title="Entrelacs Wellbeing Portal")
    if allowed_origins:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=list(allowed_origins),
            allow_credentials=False,
            allow_methods=["GET", "POST", "PUT"],
            allow_headers=["Authorization", "Content-Type"],
        )
    app.state.connection_factory = connection_factory
    app.state.token_service = token_service
    app.state.clock = clock
    app.state.reporting_month_start = reporting_month_start
    app.state.dummy_hash = hash_password(secrets.token_urlsafe(32))
    install_exception_handlers(app)
    app.include_router(router)

    @app.get("/health", include_in_schema=False)
    def health() -> dict[str, str]:
        return {"status": "ok"}

    return app
