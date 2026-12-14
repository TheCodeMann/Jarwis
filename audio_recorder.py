import numpy as np


class AudioRecorder:

    def __init__(self, sample_rate=16000):
        self.sample_rate = sample_rate

    def record(self, stream, duration=5):

        audio, overflow = stream.read(
            self.sample_rate * duration
        )

        return audio.flatten().astype(np.float32) / 32768.0