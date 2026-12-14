import sounddevice as sd
from openwakeword.model import Model

model = Model(
    wakeword_models=["hey_jarvis"],
    inference_framework="onnx"
)

print("Waiting for Hey Jarvis...")

with sd.InputStream(
    samplerate=16000,
    channels=1,
    dtype="int16",
    blocksize=1280
) as stream:

    while True:
        audio, _ = stream.read(1280)

        predictions = model.predict(audio.flatten())

        for name, score in predictions.items():
            if score >= 0.8:
                print("Jarvis activated!")
                model.reset()