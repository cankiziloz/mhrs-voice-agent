import sounddevice as sd
import torch

from silero_vad import load_silero_vad, VADIterator

sample_rate = 16000
chunk_size = 512

model = load_silero_vad()

vad = VADIterator(
    model,
    sampling_rate=sample_rate,
    min_silence_duration_ms=700
)

def on_audio(indata, frames, time_info, status):
    if status:
        print(status)

    audio_chunk = torch.from_numpy(indata[:, 0].copy())

    event = vad(audio_chunk, return_seconds=True)

    if event:
        if "start" in event:
            print("Konuşma başladı.")
        elif "end" in event:
            print("Konuşma bitti.")

print("Konuşabilirsin. Çıkmak için Enter tuşuna bas.")

with sd.InputStream(
    samplerate=sample_rate,
    channels=1,
    dtype="float32",
    blocksize=chunk_size,
    callback=on_audio
):
    input()
