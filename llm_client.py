import json
import os
from urllib import error, request

from dotenv import load_dotenv

load_dotenv()


class LLMClient:
    def __init__(self, base_url=None, timeout=60):
        self.base_url = base_url or os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/api/generate")
        self.timeout = timeout

    def _build_full_prompt(self, prompt, user_prompt):
        return f"{prompt}\n\nUser question: {user_prompt}"

    def _get_model_name(self):
        return os.getenv("OLLAMA_MODEL", "llama3.2")

    def generate_response(self, prompt, user_prompt):
        full_prompt = self._build_full_prompt(prompt, user_prompt)

        try:
            payload = {
                "model": self._get_model_name(),
                "prompt": full_prompt,
                "stream": False,
            }
            req = request.Request(
                self.base_url,
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
            with request.urlopen(req, timeout=self.timeout) as response:
                data = json.loads(response.read().decode("utf-8"))
            return data.get("response", "").strip()
        except error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="ignore")
            return f"Ollama error ({exc.code}): {body}"
        except Exception as exc:
            return f"Unexpected error: {exc}"
