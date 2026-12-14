from openwakeword.model import Model


class WakeWordDetector:

    def __init__(self, threshold=0.8):
        self.threshold = threshold

        self.model = Model(
            wakeword_models=["hey_jarvis"],
            inference_framework="onnx"
        )

    def detect(self, audio):
        predictions = self.model.predict(audio.flatten())

        return any(
            score >= self.threshold
            for score in predictions.values()
        )

    def reset(self):
        self.model.reset()