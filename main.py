import sounddevice as sd
from wake_word import WakeWordDetector
from speech_to_text import SpeechToText
from audio_recorder import AudioRecorder
from command_classifier import CommandClassifier
from command_executor import CommandExecutor


detector = WakeWordDetector(threshold=0.8)
whisper = SpeechToText()
recorder = AudioRecorder()
command_clasifier=CommandClassifier()
command_executor=CommandExecutor()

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

            commands=command_clasifier.predict(text)

            for command in commands:
                if command=='decrease_volume':
                    command_executor.decrease_volume(10)

                if command=='increase_volume':
                    command_executor.increase_volume(10)
                                    

                if command=='increase_brightness':
                    command_executor.increase_brightness(10)
                
                if command=='decrease_brightness':
                    command_executor.decrease_brightness(10)                                
                

    

            print("Waiting for Hey Jarvis...")