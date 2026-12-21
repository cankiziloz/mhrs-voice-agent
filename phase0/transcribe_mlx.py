import mlx_whisper

audio_file = "01_merhaba.wav"
audio_file = "02_dahiliye.wav"
audio_file = "03_ayse_yilmaz.wav"
#audio_file = "04_dont_cancel.wav"

#audio_file = "hello.wav"
#audio_file = "cardiology.wav"


result = mlx_whisper.transcribe(
    audio_file,
    path_or_hf_repo="mlx-community/whisper-small-mlx",
    language="tr"
)

print(result["text"])
