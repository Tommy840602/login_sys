import secrets
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.user import User
from app.models.oauth_account import OAuthAccount
from app.core.oauth import google_auth_url, github_auth_url, microsoft_auth_url
from app.services.oauth_service import (
    exchange_google_code,
    exchange_github_code,
    exchange_microsoft_code,
)
from app.core.security import create_access_token, create_refresh_token
from app.core.config import settings

router = APIRouter(prefix="/oauth", tags=["oauth"])

OAUTH_STATE_COOKIE_PREFIX = "oauth_state_"
OAUTH_STATE_MAX_AGE_SECONDS = 600


def issue_frontend_redirect(user_id: str, role: str) -> RedirectResponse:
    access_token = create_access_token(user_id, role)
    refresh_token = create_refresh_token(user_id)
    url = (
        f"{settings.FRONTEND_URL}/oauth-success"
        f"?access_token={access_token}&refresh_token={refresh_token}&role={role}"
    )
    return RedirectResponse(url=url)


def _oauth_state_cookie_name(provider: str) -> str:
    return f"{OAUTH_STATE_COOKIE_PREFIX}{provider}"


def _set_oauth_state_cookie(response: RedirectResponse, provider: str, state: str) -> None:
    response.set_cookie(
        key=_oauth_state_cookie_name(provider),
        value=state,
        max_age=OAUTH_STATE_MAX_AGE_SECONDS,
        httponly=True,
        secure=settings.BACKEND_URL.startswith("https://"),
        samesite="lax",
    )


def _validate_oauth_state(request: Request, provider: str, state: str | None) -> str:
    if not state:
        raise HTTPException(status_code=400, detail="Missing OAuth state parameter")

    cookie_name = _oauth_state_cookie_name(provider)
    stored_state = request.cookies.get(cookie_name)
    if not stored_state:
        raise HTTPException(status_code=400, detail="Missing or expired OAuth state token")

    if stored_state != state:
        raise HTTPException(status_code=400, detail="Mismatched OAuth state token")

    return cookie_name


def find_or_create_user(db: Session, provider: str, provider_user_id: str, email: str | None) -> User:
    account = (
        db.query(OAuthAccount)
        .filter(
            OAuthAccount.provider == provider,
            OAuthAccount.provider_user_id == provider_user_id,
        )
        .first()
    )
    if account:
        return db.query(User).filter(User.id == account.user_id).first()

    user = None
    if email:
        user = db.query(User).filter(User.email == email.lower()).first()

    if not user:
        user = User(
            email=(email or f"{provider_user_id}@{provider}.local").lower(),
            role="member",
            is_email_verified=True if email else False,
            is_phone_verified=False,
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    account = OAuthAccount(
        user_id=user.id,
        provider=provider,
        provider_user_id=provider_user_id,
        email=email,
    )
    db.add(account)
    db.commit()
    return user


@router.get("/google/login")
def google_login():
    state = secrets.token_urlsafe(24)
    response = RedirectResponse(url=google_auth_url(state))
    _set_oauth_state_cookie(response, "google", state)
    return response


@router.get("/google/callback")
async def google_callback(code: str, request: Request, state: str | None = None, db: Session = Depends(get_db)):
    state_cookie_name = _validate_oauth_state(request, "google", state)
    profile = await exchange_google_code(code)
    user = find_or_create_user(
        db=db,
        provider="google",
        provider_user_id=profile["sub"],
        email=profile.get("email"),
    )
    response = issue_frontend_redirect(str(user.id), user.role)
    response.delete_cookie(key=state_cookie_name)
    return response


@router.get("/github/login")
def github_login():
    state = secrets.token_urlsafe(24)
    response = RedirectResponse(url=github_auth_url(state))
    _set_oauth_state_cookie(response, "github", state)
    return response


@router.get("/github/callback")
async def github_callback(code: str, request: Request, state: str | None = None, db: Session = Depends(get_db)):
    state_cookie_name = _validate_oauth_state(request, "github", state)
    data = await exchange_github_code(code)
    gh_user = data["user"]
    emails = data["emails"]

    primary_email = None
    for item in emails:
        if item.get("primary") and item.get("verified"):
            primary_email = item.get("email")
            break
    if primary_email is None and gh_user.get("email"):
        primary_email = gh_user.get("email")

    user = find_or_create_user(
        db=db,
        provider="github",
        provider_user_id=str(gh_user["id"]),
        email=primary_email,
    )
    response = issue_frontend_redirect(str(user.id), user.role)
    response.delete_cookie(key=state_cookie_name)
    return response


@router.get("/microsoft/login")
def microsoft_login():
    state = secrets.token_urlsafe(24)
    response = RedirectResponse(url=microsoft_auth_url(state))
    _set_oauth_state_cookie(response, "microsoft", state)
    return response


@router.get("/microsoft/callback")
async def microsoft_callback(code: str, request: Request, state: str | None = None, db: Session = Depends(get_db)):
    state_cookie_name = _validate_oauth_state(request, "microsoft", state)
    profile = await exchange_microsoft_code(code)
    user = find_or_create_user(
        db=db,
        provider="microsoft",
        provider_user_id=profile["id"],
        email=profile.get("mail") or profile.get("userPrincipalName"),
    )
    response = issue_frontend_redirect(str(user.id), user.role)
    response.delete_cookie(key=state_cookie_name)
    return response
