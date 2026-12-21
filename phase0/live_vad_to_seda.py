import queue
import threading

from audio_capture import Microphone
from stt_seda import SedaTranscriber
from turn_buffer import TurnBuffer
from vad import VoiceActivityDetector


sample_rate = 16000
audio_queue = queue.Queue()

microphone = Microphone(sample_rate=sample_rate)
vad = VoiceActivityDetector(sample_rate=sample_rate)
turn_buffer = TurnBuffer()
transcriber = SedaTranscriber()


def transcribe_in_background():
    while True:
        complete_audio = audio_queue.get()
        text = transcriber.transcribe(complete_audio, sample_rate)

        print("\nSeda metni:")
        print(text)
        print()


def on_audio(audio_chunk):
    event = vad.check(audio_chunk)

    if event and "start" in event:
        print("\nKonuşma başladı.")

    complete_audio = turn_buffer.add(audio_chunk, event)

    if complete_audio is not None:
        print("Konuşma bitti. Seda'ya gönderiliyor...")
        audio_queue.put(complete_audio)


worker = threading.Thread(
    target=transcribe_in_background,
    daemon=True,
)

worker.start()
microphone.listen(on_audio)
