from sedalib import Recognizer


class SedaTranscriber:
    def __init__(self):
        self.recognizer = Recognizer.from_pretrained(
            "atasoglu/seda-v0.2",
            mode="accurate",
            punctuate=False,
        )

    def transcribe(self, audio, sample_rate):
        return self.recognizer.transcribe(audio, sample_rate)
