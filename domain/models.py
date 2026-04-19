from dataclasses import dataclass

@dataclass
class SentimentResult:
    label: str
    confidence: float

    def to_friendly_string(self) -> str:
        return f"Sentimiento: {self.label} (Confianza: {self.confidence:.2f}%)"