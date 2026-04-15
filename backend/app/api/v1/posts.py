from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.api.deps import get_current_user
from app.core.rbac import require_role
from app.models.post import Post
from app.schemas.post import PostCreateRequest

router = APIRouter(prefix="/posts", tags=["posts"])


@router.get("")
def list_posts(db: Session = Depends(get_db)):
    return (
        db.query(Post)
        .filter(Post.is_deleted == False)  # noqa: E712
        .order_by(Post.created_at.desc())
        .all()
    )


@router.post("")
def create_post(
    payload: PostCreateRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    require_role(current_user.role, "member")

    post = Post(
        user_id=current_user.id,
        content=payload.content.strip(),
    )
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


@router.delete("/{post_id}")
def delete_post(
    post_id: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    require_role(current_user.role, "admin")

    post = db.query(Post).filter(Post.id == post_id, Post.is_deleted == False).first()  # noqa: E712
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    post.is_deleted = True
    db.commit()
    return {"message": "Deleted"}