import sounddevice as sd
import wave

sample_rate = 16000
record_seconds = 5

print("Kayıt başlıyor. Konuşabilirsin...")
audio = sd.rec(
    int(record_seconds * sample_rate),
    samplerate=sample_rate,
    channels=1,
    dtype="int16"
)

sd.wait()
print("Kayıt tamamlandı.")

with wave.open("recording.wav", "wb") as wav_file:
    wav_file.setnchannels(1)
    wav_file.setsampwidth(2)
    wav_file.setframerate(sample_rate)
    wav_file.writeframes(audio.tobytes())

print("recording.wav oluşturuldu.")
