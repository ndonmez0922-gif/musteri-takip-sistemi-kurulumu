import os
import re
import httpx

BASE = os.getenv("EVOLUTION_API_URL", "").rstrip("/")
KEY = os.getenv("EVOLUTION_API_KEY")
INSTANCE = os.getenv("EVOLUTION_INSTANCE")


def normalize_phone(phone: str) -> str:
    """0555 123 45 67 -> 905551234567"""
    d = re.sub(r"\D", "", phone or "")
    if d.startswith("0"):
        d = "90" + d[1:]
    elif not d.startswith("90"):
        d = "90" + d
    return d


async def send_whatsapp(phone: str, text: str) -> bool:
    """WhatsApp mesajı gönderir. Başarılıysa True döner."""
    if not (BASE and KEY and INSTANCE):
        print("WhatsApp ayarları eksik")
        return False
    try:
        async with httpx.AsyncClient(timeout=15) as client:
            r = await client.post(
                f"{BASE}/message/sendText/{INSTANCE}",
                headers={"apikey": KEY},
                json={"number": normalize_phone(phone), "text": text},
            )
                print("WhatsApp yanıt:", r.status_code, r.text[:500])
        if r.status_code not in (200, 201):
            return False
        return True
    except httpx.HTTPError as e:
        print("WhatsApp bağlantı hatası:", e)
        return False
