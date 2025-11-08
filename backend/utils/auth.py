"""
Simple authentication utilities
Demonstrates auth implementation for production apps
"""

from datetime import datetime, timedelta
from typing import Optional
import jwt
from passlib.context import CryptContext
from pydantic import BaseModel


# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT settings (in production, use environment variables)
SECRET_KEY = "demo_secret_key_change_in_production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


class User(BaseModel):
    """User model"""
    username: str
    email: str
    full_name: Optional[str] = None
    disabled: bool = False


class UserInDB(User):
    """User with hashed password"""
    hashed_password: str


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify password against hash"""
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """Hash a password"""
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Create JWT access token

    Args:
        data: Payload data (typically user info)
        expires_delta: Token expiration time

    Returns:
        Encoded JWT token
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    return encoded_jwt


def verify_token(token: str) -> Optional[dict]:
    """
    Verify and decode JWT token

    Args:
        token: JWT token string

    Returns:
        Decoded payload if valid, None otherwise
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.PyJWTError:
        return None


def authenticate_user(username: str, password: str, db: dict) -> Optional[UserInDB]:
    """
    Authenticate user credentials

    Args:
        username: Username
        password: Plain password
        db: User database (dict for demo, use real DB in production)

    Returns:
        User object if authenticated, None otherwise
    """
    user = db.get(username)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user


# Demo user database
fake_users_db = {
    "demo": UserInDB(
        username="demo",
        email="demo@example.com",
        full_name="Demo User",
        disabled=False,
        hashed_password=get_password_hash("password123")
    )
}
