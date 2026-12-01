"""Database models and connection for HH.uz Telegram Bot."""
from datetime import datetime
from sqlalchemy import (
    create_engine, Column, Integer, BigInteger, String, Boolean, DateTime,
    UniqueConstraint,
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from config import DATABASE_URL

Base = declarative_base()


class User(Base):
    """Telegram user subscribed to vacancy notifications."""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    telegram_id = Column(BigInteger, unique=True, nullable=False, index=True)
    username = Column(String(255), nullable=True)
    first_name = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<User(telegram_id={self.telegram_id}, username={self.username})>"


class SeenVacancy(Base):
    """Vacancy that has already been sent to users."""
    __tablename__ = "seen_vacancies"
    
    id = Column(Integer, primary_key=True)
    vacancy_id = Column(String(50), unique=True, nullable=False, index=True)
    notified_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<SeenVacancy(vacancy_id={self.vacancy_id})>"


class UserSeenVacancy(Base):
    """Vacancy notification history, tracked separately for each subscriber."""
    __tablename__ = "user_seen_vacancies"
    __table_args__ = (
        UniqueConstraint("telegram_id", "vacancy_id", name="uq_user_seen_vacancy"),
    )

    id = Column(Integer, primary_key=True)
    telegram_id = Column(BigInteger, nullable=False, index=True)
    vacancy_id = Column(String(50), nullable=False, index=True)
    notified_at = Column(DateTime, default=datetime.utcnow)


class UserInitialSync(Base):
    """Tracks a subscriber's one-time initial vacancy snapshot."""
    __tablename__ = "user_initial_syncs"

    telegram_id = Column(BigInteger, primary_key=True)
    is_syncing = Column(Boolean, default=False, nullable=False)
    completed_at = Column(DateTime, nullable=True)


# Database engine and session
# SQLAlchemy 2.1+ maps a bare "postgresql://" to psycopg (v3), but only
# psycopg2-binary is installed, so name the driver explicitly.
_db_url = DATABASE_URL
if _db_url.startswith("postgresql://"):
    _db_url = "postgresql+psycopg2://" + _db_url[len("postgresql://"):]
engine = create_engine(_db_url, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    """Create all database tables."""
    Base.metadata.create_all(bind=engine)


def get_db():
    """Get a database session."""
    db = SessionLocal()
    try:
        return db
    finally:
        pass  # Session will be closed by caller


# User operations
def get_or_create_user(telegram_id: int, username: str = None, first_name: str = None) -> User:
    """Get existing user or create a new one."""
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.telegram_id == telegram_id).first()
        if user:
            # Update username if changed
            if username and user.username != username:
                user.username = username
            if first_name and user.first_name != first_name:
                user.first_name = first_name
            user.is_active = True
            db.commit()
            db.refresh(user)
        else:
            user = User(
                telegram_id=telegram_id,
                username=username,
                first_name=first_name,
                is_active=True
            )
            db.add(user)
            db.commit()
            db.refresh(user)
        return user
    finally:
        db.close()


def deactivate_user(telegram_id: int) -> bool:
    """Deactivate a user (stop notifications)."""
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.telegram_id == telegram_id).first()
        if user:
            user.is_active = False
            db.commit()
            return True
        return False
    finally:
        db.close()


def get_active_users() -> list:
    """Get all active users."""
    db = SessionLocal()
    try:
        syncing_user_ids = db.query(UserInitialSync.telegram_id).filter(
            UserInitialSync.is_syncing == True
        )
        users = db.query(User).filter(
            User.is_active == True,
            ~User.telegram_id.in_(syncing_user_ids),
        ).all()
        return [(u.telegram_id, u.username, u.first_name) for u in users]
    finally:
        db.close()


def get_users_count() -> tuple:
    """Get count of active and total users."""
    db = SessionLocal()
    try:
        total = db.query(User).count()
        active = db.query(User).filter(User.is_active == True).count()
        return active, total
    finally:
        db.close()


# Vacancy operations
def is_vacancy_seen(vacancy_id: str) -> bool:
    """Check if a vacancy has already been sent."""
    db = SessionLocal()
    try:
        exists = db.query(SeenVacancy).filter(SeenVacancy.vacancy_id == vacancy_id).first()
        return exists is not None
    finally:
        db.close()


def mark_vacancy_seen(vacancy_id: str) -> None:
    """Mark a vacancy as sent."""
    db = SessionLocal()
    try:
        if not is_vacancy_seen(vacancy_id):
            seen = SeenVacancy(vacancy_id=vacancy_id)
            db.add(seen)
            db.commit()
    finally:
        db.close()


def get_seen_vacancy_ids() -> set:
    """Get all seen vacancy IDs."""
    db = SessionLocal()
    try:
        vacancies = db.query(SeenVacancy.vacancy_id).all()
        return {v.vacancy_id for v in vacancies}
    finally:
        db.close()


def is_vacancy_seen_by_user(telegram_id: int, vacancy_id: str) -> bool:
    """Return whether this vacancy has already been delivered to this user."""
    db = SessionLocal()
    try:
        return db.query(UserSeenVacancy).filter(
            UserSeenVacancy.telegram_id == telegram_id,
            UserSeenVacancy.vacancy_id == vacancy_id,
        ).first() is not None
    finally:
        db.close()


def mark_vacancy_seen_by_user(telegram_id: int, vacancy_id: str) -> None:
    """Record a successful vacancy delivery for exactly one user."""
    db = SessionLocal()
    try:
        if not db.query(UserSeenVacancy).filter(
            UserSeenVacancy.telegram_id == telegram_id,
            UserSeenVacancy.vacancy_id == vacancy_id,
        ).first():
            db.add(UserSeenVacancy(telegram_id=telegram_id, vacancy_id=vacancy_id))
            db.commit()
    finally:
        db.close()


def mark_vacancies_seen_by_user(telegram_id: int, vacancy_ids: list[str]) -> None:
    """Record a baseline snapshot so old vacancies are never replayed."""
    unique_ids = {vacancy_id for vacancy_id in vacancy_ids if vacancy_id}
    if not unique_ids:
        return

    db = SessionLocal()
    try:
        existing_ids = {
            row.vacancy_id for row in db.query(UserSeenVacancy.vacancy_id).filter(
                UserSeenVacancy.telegram_id == telegram_id,
                UserSeenVacancy.vacancy_id.in_(unique_ids),
            )
        }
        db.add_all([
            UserSeenVacancy(telegram_id=telegram_id, vacancy_id=vacancy_id)
            for vacancy_id in unique_ids - existing_ids
        ])
        db.commit()
    finally:
        db.close()


def begin_initial_sync(telegram_id: int) -> bool:
    """Start a first-subscription snapshot; return False if it is already done/running."""
    db = SessionLocal()
    try:
        sync = db.query(UserInitialSync).filter(
            UserInitialSync.telegram_id == telegram_id
        ).first()
        if sync:
            if sync.is_syncing or sync.completed_at:
                return False
            sync.is_syncing = True
        else:
            db.add(UserInitialSync(telegram_id=telegram_id, is_syncing=True))
        db.commit()
        return True
    finally:
        db.close()


def complete_initial_sync(telegram_id: int) -> None:
    """Allow the periodic checker to deliver vacancies after the snapshot is stored."""
    db = SessionLocal()
    try:
        sync = db.query(UserInitialSync).filter(
            UserInitialSync.telegram_id == telegram_id
        ).first()
        if sync:
            sync.is_syncing = False
            sync.completed_at = datetime.utcnow()
            db.commit()
    finally:
        db.close()
