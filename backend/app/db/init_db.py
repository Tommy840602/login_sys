from app.db.base import Base
from app.db.session import engine
from app.models.user import User
from app.models.post import Post
from app.models.message import Message
from app.models.oauth_account import OAuthAccount
from app.models.email_verification import EmailVerification
from app.models.phone_verification import PhoneVerification
from app.models.refresh_token import RefreshToken


def init_db() -> None:
    Base.metadata.create_all(bind=engine)