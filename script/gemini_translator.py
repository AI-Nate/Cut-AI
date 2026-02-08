"""
Gemini Translator - Translate text using Gemini 3.0 Pro.
Self-contained utility for batch translation with caching.
"""
import logging
from typing import List, Dict
from google import genai
from google.genai import types

import config

logger = logging.getLogger(__name__)


class GeminiTranslator:
    """Translate text using Gemini 3.0 Pro with batch support and caching."""

    def __init__(self):
        if not config.VERTEX_AI_API_KEY:
            raise ValueError("VERTEX_AI_API_KEY not set in environment")

        self.client = genai.Client(
            vertexai=True,
            api_key=config.VERTEX_AI_API_KEY,
        )
        self.model = config.GEMINI_MODEL
        self._cache: Dict[str, str] = {}

    def translate_batch(
        self,
        texts: List[str],
        target_language: str = "Chinese"
    ) -> List[str]:
        """
        Translate a batch of texts to target language.
        Uses a single API call for efficiency.

        Args:
            texts: List of English texts to translate
            target_language: Target language name (default: Chinese)

        Returns:
            List of translated texts (same order as input)
        """
        if not texts:
            return []

        # Check cache for already translated texts
        uncached_indices = []
        uncached_texts = []
        results = [""] * len(texts)

        for i, text in enumerate(texts):
            cache_key = f"{target_language}:{text}"
            if cache_key in self._cache:
                results[i] = self._cache[cache_key]
            else:
                uncached_indices.append(i)
                uncached_texts.append(text)

        if not uncached_texts:
            logger.info(f"All {len(texts)} texts found in cache")
            return results

        logger.info(f"Translating {len(uncached_texts)} texts to {target_language}...")

        # Build prompt for batch translation
        numbered_texts = "\n".join(
            f"{i+1}. {text}"
            for i, text in enumerate(uncached_texts)
        )

        prompt = f"""Translate the following English subtitles to {target_language}.
Keep the translations concise and natural for video subtitles.
Return ONLY the translations in the same numbered format, one per line.

{numbered_texts}

Output format (translations only, same numbering):
1. [translation 1]
2. [translation 2]
..."""

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=[types.Content(
                    role="user",
                    parts=[types.Part(text=prompt)]
                )],
                config=types.GenerateContentConfig(
                    temperature=0.3,
                    max_output_tokens=65536
                )
            )

            response_text = (response.text or "").strip()

            # Parse numbered translations
            translations = self._parse_numbered_response(response_text, len(uncached_texts))

            # Store results and update cache
            for i, idx in enumerate(uncached_indices):
                translated = translations[i] if i < len(translations) else uncached_texts[i]
                results[idx] = translated
                cache_key = f"{target_language}:{uncached_texts[i]}"
                self._cache[cache_key] = translated

            logger.info(f"Successfully translated {len(uncached_texts)} texts")
            return results

        except Exception as e:
            logger.error(f"Translation failed: {e}")
            # Return original texts on failure
            for i, idx in enumerate(uncached_indices):
                results[idx] = uncached_texts[i]
            return results

    def _parse_numbered_response(self, response: str, expected_count: int) -> List[str]:
        """Parse numbered translation response."""
        translations = []
        lines = response.strip().split('\n')

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Remove numbering (e.g., "1. ", "2. ")
            if line[0].isdigit():
                # Find the first space or period after number
                for i, char in enumerate(line):
                    if char in '. ':
                        if i + 1 < len(line):
                            line = line[i+1:].strip()
                        break

            if line:
                translations.append(line)

        # Pad with empty strings if needed
        while len(translations) < expected_count:
            translations.append("")

        return translations[:expected_count]


# Global instance
_translator = None

def get_translator() -> GeminiTranslator:
    """Get or create the global translator instance."""
    global _translator
    if _translator is None:
        _translator = GeminiTranslator()
    return _translator


def translate_texts(texts: List[str], target_language: str = "Chinese") -> List[str]:
    """
    Convenience function to translate a list of texts.

    Args:
        texts: List of texts to translate
        target_language: Target language (default: Chinese)

    Returns:
        List of translated texts
    """
    translator = get_translator()
    return translator.translate_batch(texts, target_language)
