from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.db.session import engine
from app.db.deps import get_db
from app.db.models.user import User, Base
from app.schemas.user import UserCreate, UserRead
from app.core.security import hash_password
from app.core.logging import setup_logging


# Initialize logging before creating the FastAPI instance
setup_logging()
# Now import the standard logging module for use in files
import logging

logger = logging.getLogger(__name__)

# create tables (optional if already done)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="PyCourse API")


@app.get("/")
def root():
    return {"message": "Course API running..."}


@app.post("/signup", response_model=UserRead)
def signup(user_in: UserCreate, db: Session = Depends(get_db)):

    logger.info(f"-> IN: sign up attempt for email {user_in.email}")

    # Check if user exists
    user = db.query(User).filter(User.email == user_in.email).first()
    if user:
        logger.warning(
            f"<- OUT (400): Signup failed. Email {user_in.email} is already registered"
        )
        raise HTTPException(status_code=400, detail="Email already registered")

    try:
        # Hash password

        print(f"password: {user_in.password}")
        # print(f'hashed_pw: {hashed_pw}')
        hashed_pw = hash_password(user_in.password)

        hashed_pw

        # create new user
        new_user = User(
            name=user_in.name, email=user_in.email, hashed_password=hashed_pw
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        logger.info(f"<- OUT (200): User create successfully. ID: {new_user.id}")
        return new_user
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(
            f"<- OUT (500): Critical database error during signup for {user_in.email}: {str(e)}"
        )
        raise HTTPException(status_code=500, detail="Internal server error")
    except Exception as e:
        logger.error(
            f"<- OUT (500): Unexpected error during signup for {user_in.email}: {str(e)}"
        )
        raise HTTPException(status_code=500, detail="An unexpected error occurred")
