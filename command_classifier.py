from pathlib import Path

import torch
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)


class CommandClassifier:

    def __init__(self, threshold=0.5):

        self.threshold = threshold

        model_path = (
            Path(__file__).resolve().parent
            / "models"
            / "jarvis_bert"
        )

        self.device = torch.device(
            "cuda" if torch.cuda.is_available() else "cpu"
        )

        self.tokenizer = AutoTokenizer.from_pretrained(
            model_path
        )

        self.model = AutoModelForSequenceClassification.from_pretrained(
            model_path
        ).to(self.device)

        self.model.eval()

    @torch.inference_mode()
    def predict(self, text):

        inputs = self.tokenizer(
            text,
            truncation=True,
            max_length=64,
            return_tensors="pt"
        ).to(self.device)

        outputs = self.model(**inputs)

        probabilities = torch.sigmoid(
            outputs.logits
        )[0]

        commands = []

        for index, probability in enumerate(probabilities):

            if probability.item() >= self.threshold:

                label = self.model.config.id2label[index]

                commands.append(label)

        return commands