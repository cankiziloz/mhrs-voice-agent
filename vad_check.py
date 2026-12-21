import soundfile as sf
import torch

from silero_vad import load_silero_vad, get_speech_timestamps

audio_file = "01_merhaba.wav"

audio, sample_rate = sf.read(audio_file)

if audio.ndim > 1:
    audio = audio[:, 0]

audio_tensor = torch.from_numpy(audio).float()

model = load_silero_vad()

speech_parts = get_speech_timestamps(
    audio_tensor,
    model,
    sampling_rate=sample_rate,
    return_seconds=True
)

print("Konuşma bölümleri:")
for part in speech_parts:
    print(part)
