from urllib.error import URLError

from llm import get_response

print("Randevu asistanı başladı. Çıkmak için 'çık' yaz.")

while True:
    user_text = input("Sen: ").strip()

    if user_text.lower() == "çık":
        break
    if not user_text:
        continue

    try:
        answer = get_response(user_text)
        print("Asistan:", answer)
    except URLError as error:
        print("Ollama'ya ulaşılamadı veya istek başarısız oldu:", error)
