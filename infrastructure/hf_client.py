from dotenv import load_dotenv
import httpx
import os
from domain.models import SentimentResult

load_dotenv()

class HuggingFaceClient:
    def __init__(self):
        self.api_url = "https://router.huggingface.co/hf-inference/models/ignacio-ave/beto-sentiment-analysis-spanish"
        self.token = os.getenv("HF_TOKEN")

    async def fetch_sentiment(self, text: str) -> SentimentResult:
        headers = {"Authorization": f"Bearer {self.token}"}
        async with httpx.AsyncClient() as client:
            response = await client.post(self.api_url, headers=headers, json={"inputs": text})
            response.raise_for_status()
            
            data = response.json()
            # Asumiendo el formato [[{'label': '...', 'score': ...}]]
            prediction = data[0][0]
            return SentimentResult(
                label=prediction['label'],
                confidence=prediction['score'] * 100
            )