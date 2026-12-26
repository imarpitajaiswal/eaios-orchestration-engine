import jwt
from app.core.config import settings
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.user import User
from app.core.security import verify_password, create_access_token
from app.schemas.token import Token

router = APIRouter()

# 1. Define the OAuth2 Scheme
# This exact line is what tells Swagger UI to render the green "Authorize" button
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login/access-token")

@router.post("/login/access-token", response_model=Token)
def login_access_token(
    db: Session = Depends(get_db), 
    form_data: OAuth2PasswordRequestForm = Depends()
) -> dict:
    """OAuth2 compatible token login, required for Next.js frontend."""
    user = db.query(User).filter(User.email == form_data.username).first()
    
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user account")
    
    return {
        "access_token": create_access_token(subject=user.email),
        "token_type": "bearer",
    }

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    unauthorized = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                                   detail="Invalid or expired access token",
                                   headers={"WWW-Authenticate": "Bearer"})
    try:
        claims = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM],
                            options={"require": ["exp", "sub"]})
        subject = claims["sub"]
        if not isinstance(subject, str) or not subject:
            raise unauthorized
    except jwt.InvalidTokenError:
        raise unauthorized
    user = db.query(User).filter(User.email == subject).first()
    if user is None or not user.is_active:
        raise unauthorized
    return user

@router.get("/verify-token")
def verify_secure_access(user: User = Depends(get_current_user)):
    return {"status": "success", "message": "Access token verified."}
