"""Database connection and session management."""

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

Base = declarative_base()


def get_engine(database_url: str):
    """
    Create SQLAlchemy engine.

    Args:
        database_url: Database connection URL

    Returns:
        SQLAlchemy engine instance
    """
    return create_engine(
        database_url,
        connect_args={"check_same_thread": False} if "sqlite" in database_url else {},
    )


def get_session_factory(engine):
    """
    Create session factory.

    Args:
        engine: SQLAlchemy engine instance

    Returns:
        Session factory
    """
    return sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_session(database_url: str) -> Session:
    """
    Create a new database session.

    Args:
        database_url: Database connection URL

    Returns:
        SQLAlchemy session
    """
    engine = get_engine(database_url)
    SessionFactory = get_session_factory(engine)
    return SessionFactory()


def init_db(engine):
    """
    Initialize database schema.

    Creates all tables defined in Base metadata.

    Args:
        engine: SQLAlchemy engine instance
    """
    Base.metadata.create_all(bind=engine)
