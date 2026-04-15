import secrets
from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.user import User
from app.models.email_verification import EmailVerification
from app.models.refresh_token import RefreshToken
from app.schemas.auth import (
    RegisterRequest,
    LoginRequest,
    SendSmsRequest,
    VerifySmsRequest,
    TokenResponse,
)
from app.services.recaptcha_service import verify_recaptcha
from app.services.email_service import send_email_verification
from app.services.sms_service import send_sms_verification, check_sms_verification
from app.core.config import settings
from app.core.url import build_url
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    hash_token,
)

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register")
async def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    await verify_recaptcha(payload.recaptcha_token)

    exists = db.query(User).filter(User.email == payload.email.lower()).first()
    if exists:
        raise HTTPException(status_code=409, detail="Email already registered")

    user = User(
        email=payload.email.lower(),
        password_hash=hash_password(payload.password),
        phone=payload.phone,
        role="member",
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    token = secrets.token_urlsafe(32)
    verification = EmailVerification(
        user_id=user.id,
        token=token,
        expires_at=datetime.now(timezone.utc) + timedelta(hours=24),
    )
    db.add(verification)
    db.commit()

    verify_url = build_url(
        settings.FRONTEND_URL,
        "/verify-email",
        {"token": token},
    )
    send_email_verification(user.email, verify_url)

    if user.phone:
        send_sms_verification(user.phone)

    return {"message": "Registered. Please verify email and phone."}


@router.get("/verify-email")
def verify_email(token: str = Query(...), db: Session = Depends(get_db)):
    row = db.query(EmailVerification).filter(EmailVerification.token == token).first()
    if not row:
        raise HTTPException(status_code=404, detail="Invalid token")
    if row.used_at is not None:
        raise HTTPException(status_code=400, detail="Token already used")
    if row.expires_at.replace(tzinfo=timezone.utc) < datetime.now(timezone.utc):
        raise HTTPException(status_code=400, detail="Token expired")

    user = db.query(User).filter(User.id == row.user_id).first()
    user.is_email_verified = True
    row.used_at = datetime.now(timezone.utc)
    db.commit()
    return {"message": "Email verified"}


@router.post("/send-sms")
def send_sms(payload: SendSmsRequest):
    send_sms_verification(payload.phone)
    return {"message": "OTP sent"}


@router.post("/verify-sms")
def verify_sms(payload: VerifySmsRequest, db: Session = Depends(get_db)):
    ok = check_sms_verification(payload.phone, payload.code)
    if not ok:
        raise HTTPException(status_code=400, detail="Invalid OTP")

    user = db.query(User).filter(User.phone == payload.phone).first()
    if user:
        user.is_phone_verified = True
        db.commit()

    return {"message": "Phone verified"}


@router.post("/login", response_model=TokenResponse)
async def login(payload: LoginRequest, db: Session = Depends(get_db)):
    await verify_recaptcha(payload.recaptcha_token)

    user = db.query(User).filter(User.email == payload.email.lower()).first()
    if not user or not user.password_hash:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = create_access_token(str(user.id), user.role)
    refresh_token = create_refresh_token(str(user.id))

    token_row = RefreshToken(
        user_id=user.id,
        token_hash=hash_token(refresh_token),
        expires_at=datetime.now(timezone.utc) + timedelta(days=7),
    )
    db.add(token_row)
    db.commit()

    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        role=user.role,
    )
