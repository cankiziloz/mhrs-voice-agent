from sedalib import Recognizer, read_wav

audio_file = "01_merhaba.wav"
audio_file = "02_dahiliye.wav"
audio_file = "03_ayse_yilmaz.wav"
#audio_file = "04_dont_cancel.wav"

#audio_file = "hello.wav"
#audio_file = "cardiology.wav"

samples, sample_rate = read_wav(audio_file)

recognizer = Recognizer.from_pretrained(
    "atasoglu/seda-v0.2",
    mode="accurate",
    punctuate=True
)

text = recognizer.transcribe(samples, sample_rate)

print(text)
