from faster_whisper import WhisperModel


class SpeechToText:

    def __init__(self):
        self.model = WhisperModel(
            "base",
            device="cpu",
            compute_type="int8"
        )

    def transcribe(self, audio):
        segments, info = self.model.transcribe(
            audio,
            language="en",
            beam_size=1
        )

        text = " ".join(
            segment.text.strip()
            for segment in segments
        )
        print(text)
        return text