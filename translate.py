import os

import requests
from dotenv import load_dotenv

load_dotenv()

_TRANSLATE_URL = "https://api.lecto.ai/v1/translate/text"


def translate_text(text):
    api_key = os.getenv("API_KEY")
    if not api_key:
        raise RuntimeError(
            "Set the API_KEY environment variable to use translation."
        )

    try:
        response = requests.post(
            _TRANSLATE_URL,
            headers={
                "X-API-Key": api_key,
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            json={
                "texts": [text],
                "to": ["ja"],
                "from": "en",
            },
            timeout=15,
        )
        response.raise_for_status()
    except requests.RequestException as error:
        status = getattr(error.response, "status_code", None)
        if status is not None:
            raise RuntimeError(
                f"Translation API request failed with status {status}."
            ) from error
        raise RuntimeError("Could not connect to Translation API.") from error

    try:
        translated_text = response.json()["translations"][0]["translated"][0]
    except (ValueError, KeyError, IndexError, TypeError) as error:
        raise RuntimeError("Translation API returned an invalid response.") from error

    return translated_text