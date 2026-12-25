from ema_lightning import EMA

tts = EMA()

speech = tts.say(
    "Merhaba, size nasıl yardımcı olabilirim?",
    path="ema_test.wav"
)

print("Ses dosyası oluşturuldu.")
print("Ses süresi:", speech.duration, "saniye")
