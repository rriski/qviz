"""FastAPI dependencies for dependency injection."""

from collections.abc import Generator

from fastapi import Depends
from sqlalchemy.orm import Session

from app.config import settings
from app.storage.database import get_engine, get_session_factory, init_db
from app.storage.repository import CircuitRepository


def get_db_session() -> Generator[Session, None, None]:
    """
    Dependency to get database session.

    Yields:
        SQLAlchemy session
    """
    engine = get_engine(settings.database_url)
    init_db(engine)
    SessionFactory = get_session_factory(engine)
    session = SessionFactory()
    try:
        yield session
    finally:
        session.close()


def get_repository(
    session: Session = Depends(get_db_session),
) -> CircuitRepository:
    """
    Dependency to get circuit repository.

    Args:
        session: Database session

    Returns:
        CircuitRepository instance
    """
    return CircuitRepository(session)
