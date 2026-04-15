from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.api.deps import get_current_user
from app.core.rbac import require_role
from app.models.user import User

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/users")
def list_users(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    require_role(current_user.role, "admin")
    return db.query(User).order_by(User.created_at.desc()).all()