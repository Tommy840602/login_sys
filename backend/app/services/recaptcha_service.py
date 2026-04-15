import httpx
from fastapi import HTTPException, status
from app.core.config import settings


async def verify_recaptcha(token: str) -> None:
    if not token:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Missing reCAPTCHA token")

    async with httpx.AsyncClient(timeout=10.0) as client:
        resp = await client.post(
            "https://www.google.com/recaptcha/api/siteverify",
            data={
                "secret": settings.RECAPTCHA_SECRET_KEY,
                "response": token,
            },
        )
        data = resp.json()

    if not data.get("success"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"reCAPTCHA failed: {data.get('error-codes', [])}",
        )