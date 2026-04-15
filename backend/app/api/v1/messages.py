from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.api.deps import get_current_user
from app.core.rbac import require_role
from app.models.message import Message
from app.schemas.message import MessageCreateRequest

router = APIRouter(prefix="/messages", tags=["messages"])


@router.post("")
def create_message(
    payload: MessageCreateRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    require_role(current_user.role, "member")

    row = Message(
        sender_user_id=current_user.id,
        receiver_user_id=payload.receiver_user_id,
        content=payload.content.strip(),
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row