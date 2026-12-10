
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


PROJECT_ROOT = Path(__file__).resolve().parents[3]
load_dotenv(PROJECT_ROOT / ".env")


class PPIOClient:

    def __init__(self):
        self.api_key = os.getenv("PPIO_API_KEY")
        self.base_url = os.getenv("PPIO_BASE_URL")
        self.model = os.getenv("PPIO_MODEL")

        if not all([self.api_key, self.base_url, self.model]):
            raise ValueError("Missing PPIO configuration.")

        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
            timeout=60.0,
            max_retries=0
        )

    def generate(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": "You are a careful university mathematics tutor."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            max_tokens=1024,
            stream=False
        )

        return response.choices[0].message.content or ""


if __name__ == "__main__":
    ai = PPIOClient()

    print("Testing PPIO connection...")
    print("Model:", ai.model)

    result = ai.generate(
        "Calculate the derivative of f(x) = x^3 + 2x^2 - 5x. "
        "Explain the solution step by step."
    )

    print("\nAI Response:\n")
    print(result)
