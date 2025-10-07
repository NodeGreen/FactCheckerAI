from dataclasses import dataclass

@dataclass
class FactCheckRequest:
    """
    Represents a single fact-checking request.
    For now, it contains the full transcript text of the analyzed video.
    """
    text: str


@dataclass
class FactCheckResult:
    """
    Represents the AI model's evaluation of the video's factual accuracy.
    - accuracy: a float between 0.0 and 1.0 (higher means more accurate)
    - comment: an optional short explanation
    """
    accuracy: float
    comment: str
