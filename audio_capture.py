import sounddevice as sd


class Microphone:
    def __init__(self, sample_rate=16000, chunk_size=512):
        self.sample_rate = sample_rate
        self.chunk_size = chunk_size

    def listen(self, on_chunk):
        def callback(indata, frames, time_info, status):
            if status:
                print(status)

            audio_chunk = indata[:, 0].copy()
            on_chunk(audio_chunk)

        print("Konuşabilirsin. Çıkmak için Enter tuşuna bas.")

        with sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            dtype="float32",
            blocksize=self.chunk_size,
            callback=callback,
        ):
            input()
