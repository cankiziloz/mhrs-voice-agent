import whisper

audio_file = "01_merhaba.wav"
#audio_file = "02_dahiliye.wav"
#audio_file = "03_ayse_yilmaz.wav"
#audio_file = "04_dont_cancel.wav"

#audio_file = "hello.wav"
#audio_file = "cardiology.wav"

model = whisper.load_model("small")

result = model.transcribe(
    audio_file,
    language="tr",
    fp16=False
)

print(result["text"])

