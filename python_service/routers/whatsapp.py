from fastapi import APIRouter
from services.whatsapp import send_whatsapp

router = APIRouter(prefix="/whatsapp", tags=["whatsapp"])


@router.get("/test")
async def test(phone: str, mesaj: str = "Test mesajı"):
    ok = await send_whatsapp(phone, mesaj)
    return {"gonderildi": ok}
