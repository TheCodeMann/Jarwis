import sounddevice as sd
from wake_word import WakeWordDetector
from speech_to_text import SpeechToText
from audio_recorder import AudioRecorder


detector = WakeWordDetector(threshold=0.8)
whisper = SpeechToText()
recorder = AudioRecorder()

print("Waiting for Hey Jarvis...")

with sd.InputStream(
    samplerate=16000,
    channels=1,
    dtype="int16",
    blocksize=1280
) as stream:

    while True:

        audio, _ = stream.read(1280)

        wake_word = detector.detect(audio)

        if wake_word:

            print("Jarvis activated!")
            print("Listening to your command...")

            command_audio = recorder.record(stream, duration=5)

            text = whisper.transcribe(command_audio)

            print(text)

            detector.reset()

            print("Waiting for Hey Jarvis...")