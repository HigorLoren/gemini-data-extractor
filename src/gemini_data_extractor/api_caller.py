from typing import Optional
from mimetypes import MimeTypes
from google import genai
from google.genai.types import Part

from .constants import MODEL_ID

__all__ = ["ApiCaller"]


class ApiCaller:
    def __init__(self, api_key: str) -> None:
        self._api_key: str = api_key
        self._genai_client = genai.Client(api_key=self._api_key)

    def extract(
        self,
        path: str,
        prompt_path: Optional[str] = None,
        prompt: Optional[str] = None,
        verbose: bool = False,
    ) -> str:
        if prompt_path and prompt:
            raise ValueError("Cannot provide both prompt_path and prompt")
        elif prompt_path is None and prompt is None:
            raise ValueError("Either prompt_path or prompt must be provided")

        if verbose:
            print(f"[verbose] Extracting data from: {path}")

        prompt_resolved: Part | str

        if prompt_path:
            prompt_resolved = self._get_prompt_part(prompt_path)
        else:
            prompt_resolved = prompt  # type: ignore

        if verbose:
            print(f"[verbose] Calling Gemini API with model: {MODEL_ID}")

        response = self._genai_client.models.generate_content(
            model=MODEL_ID, contents=[prompt_resolved, self._get_file_part(path)]
        )

        if verbose:
            print("[verbose] Received response from Gemini API")

        if response.text is None:
            raise ValueError("Gemini did not return any text content")

        return response.text

    def _get_file_part(self, path: str) -> Part:
        mime_type = MimeTypes().guess_type(path)[0] or "application/octet-stream"

        with open(path, "rb") as f:
            return Part.from_bytes(data=f.read(), mime_type=mime_type)

    def _get_prompt_part(
        self,
        prompt_path: str,
    ) -> Part:
        with open(prompt_path, "r", encoding="utf-8") as f:
            return Part.from_text(text=f.read())
