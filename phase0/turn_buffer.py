from collections import deque

import numpy as np


class TurnBuffer:
    def __init__(self, pre_roll_chunks=10):
        self.pre_roll = deque(maxlen=pre_roll_chunks)
        self.recording = False
        self.chunks = []

    def add(self, audio_chunk, event):
        self.pre_roll.append(audio_chunk)

        if event and "start" in event:
            self.recording = True
            self.chunks = list(self.pre_roll)

        elif self.recording:
            self.chunks.append(audio_chunk)

        if event and "end" in event and self.recording:
            self.recording = False
            complete_audio = np.concatenate(self.chunks)
            self.chunks = []
            return complete_audio

        return None
