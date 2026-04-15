from fastapi import HTTPException, status

ROLE_LEVEL = {
    "visitor": 0,
    "member": 1,
    "admin": 2,
}


def require_role(current_role: str, min_role: str) -> None:
    if ROLE_LEVEL.get(current_role, -1) < ROLE_LEVEL.get(min_role, -1):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions",
        )