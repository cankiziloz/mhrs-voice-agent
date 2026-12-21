import torch

from silero_vad import load_silero_vad, VADIterator


class VoiceActivityDetector:
    def __init__(self, sample_rate=16000, silence_ms=1200):
        model = load_silero_vad()

        self.vad = VADIterator(
            model,
            sampling_rate=sample_rate,
            min_silence_duration_ms=silence_ms,
        )

    def check(self, audio_chunk):
        chunk_tensor = torch.from_numpy(audio_chunk)
        return self.vad(chunk_tensor, return_seconds=True)
