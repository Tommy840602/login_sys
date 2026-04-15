from twilio.rest import Client
from fastapi import HTTPException
from app.core.config import settings

client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)


def send_sms_verification(phone: str) -> None:
    client.verify.v2.services(settings.TWILIO_VERIFY_SERVICE_SID) \
        .verifications \
        .create(to=phone, channel="sms")


def check_sms_verification(phone: str, code: str) -> bool:
    result = client.verify.v2.services(settings.TWILIO_VERIFY_SERVICE_SID) \
        .verification_checks \
        .create(to=phone, code=code)
    return result.status == "approved"