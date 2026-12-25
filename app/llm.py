import json
from urllib.request import Request, urlopen

from config import MODEL_NAME, OLLAMA_URL


def get_response(user_text):
    request_data = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": "Sen bir randevu sistemi asistanısın. Kısa ve anlaşılır yanıt ver. Gerçek randevu oluşturduğunu iddia etme."},
            {"role": "user", "content": user_text},
        ],
        "stream": False,
    }

    data = json.dumps(request_data).encode("utf-8")
    request = Request(OLLAMA_URL, data=data, headers={"Content-Type": "application/json"})

    with urlopen(request, timeout=120) as response:
        result = json.load(response)

    return result["message"]["content"]
