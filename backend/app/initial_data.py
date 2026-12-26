import logging
import os

from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

logger = logging.getLogger(__name__)

def init_db(db: Session) -> None:
    email = os.environ.get("EAIOS_ADMIN_EMAIL")
    password = os.environ.get("EAIOS_ADMIN_PASSWORD")
    if not email or not password or len(password) < 16:
        raise RuntimeError("Set EAIOS_ADMIN_EMAIL and EAIOS_ADMIN_PASSWORD (at least 16 characters).")
    if db.query(User).filter(User.email == email).first():
        logger.info("Administrator already exists; rotate existing passwords separately.")
        return
    user = User(email=email, hashed_password=get_password_hash(password),
                full_name="Administrator", is_superuser=True)
    db.add(user)
    db.commit()
    logger.info("Administrator created.")

def main() -> None:
    logging.basicConfig(level=logging.INFO)
    db = SessionLocal()
    try:
        init_db(db)
    finally:
        db.close()

if __name__ == "__main__":
    main()
