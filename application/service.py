from infrastructure.hf_client import HuggingFaceClient

class SentimentService:
    def __init__(self, client: HuggingFaceClient):
        self.client = client

    async def analyze(self, text: str) -> str:
        if not text:
            return "El texto está vacío."
        
        try:
            result = await self.client.fetch_sentiment(text)
            return result.to_friendly_string()
        except Exception as e:
            return f"Error en el análisis: {str(e)}"