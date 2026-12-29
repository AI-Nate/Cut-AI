"""
Gemini Analyzer - Use Gemini to identify video highlights.
Self-contained module for AI-powered transcript analysis.
"""
import json
import logging
from typing import List, Dict, Any

from google import genai
from google.genai import types

import config

logger = logging.getLogger(__name__)


class GeminiAnalyzer:
    """Analyze transcripts using Gemini to find highlights."""
    
    def __init__(self):
        if not config.VERTEX_AI_API_KEY:
            raise ValueError("VERTEX_AI_API_KEY not set in environment")
        
        # Use Vertex AI mode (same as omi/backend pattern)
        self.client = genai.Client(
            vertexai=True,
            api_key=config.VERTEX_AI_API_KEY,
        )
        self.model = config.GEMINI_MODEL
    
    def analyze_transcript(
        self, 
        transcript: str, 
        target_count: int = None
    ) -> List[Dict[str, Any]]:
        """
        Analyze transcript and identify highlights.
        
        Args:
            transcript: Full transcript text with timestamps
            target_count: Number of highlights to find (default from config)
            
        Returns:
            List of highlight dictionaries with timestamps and metadata
        """
        if target_count is None:
            target_count = config.TARGET_HIGHLIGHTS_COUNT
        
        # Build prompt
        prompt = config.HIGHLIGHT_EXTRACTION_PROMPT.format(
            target_count=target_count,
            transcript=transcript
        )
        
        logger.info(f"Analyzing transcript ({len(transcript)} chars) for {target_count} highlights...")
        
        # Call Gemini
        response = self.client.models.generate_content(
            model=self.model,
            contents=[types.Content(
                role="user",
                parts=[types.Part(text=prompt)]
            )],
            config=types.GenerateContentConfig(
                temperature=0.3,  # Lower for more consistent output
                max_output_tokens=65536  # thinking tokens count toward this
            )
        )
        
        # Extract response text
        response_text = response.text
        if not response_text:
            logger.error("Empty response from Gemini")
            return []
        
        logger.info(f"Received response ({len(response_text)} chars)")
        
        # Parse JSON response
        highlights = self._parse_json_response(response_text)
        
        # Validate and clean highlights
        validated = self._validate_highlights(highlights)
        
        logger.info(f"Found {len(validated)} valid highlights")
        return validated
    
    def _parse_json_response(self, response_text: str) -> List[Dict[str, Any]]:
        """Parse JSON from Gemini response, handling potential markdown wrapping."""
        text = response_text.strip()
        
        # Remove markdown code block if present
        if text.startswith("```"):
            lines = text.split('\n')
            # Remove first line (```json) and last line (```)
            lines = [l for l in lines if not l.strip().startswith("```")]
            text = '\n'.join(lines)
        
        try:
            data = json.loads(text)
            if isinstance(data, list):
                return data
            elif isinstance(data, dict) and 'highlights' in data:
                return data['highlights']
            else:
                logger.warning(f"Unexpected JSON structure: {type(data)}")
                return []
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON: {e}")
            logger.debug(f"Response text: {text[:500]}...")
            return []
    
    def _validate_highlights(self, highlights: List[Dict]) -> List[Dict[str, Any]]:
        """Validate and clean highlight entries."""
        validated = []
        required_fields = ['start_time', 'end_time', 'title', 'category']
        valid_categories = [
            'technical_tip', 'memorable_quote',
            'viral_story', 'viral_insight', 'viral_practical'
        ]

        for h in highlights:
            # Check required fields
            if not all(field in h for field in required_fields):
                logger.warning(f"Skipping highlight missing required fields: {h.get('title', 'unknown')}")
                continue

            # Validate category
            if h['category'] not in valid_categories:
                h['category'] = 'viral_insight'  # Default

            # Ensure key_points is a list
            if 'key_points' not in h or not isinstance(h['key_points'], list):
                h['key_points'] = []

            # Ensure reasoning exists
            if 'reasoning' not in h:
                h['reasoning'] = ''

            # Ensure hook exists
            if 'hook' not in h:
                h['hook'] = ''

            # Ensure viral_score exists
            if 'viral_score' not in h:
                h['viral_score'] = 5

            validated.append(h)

        return validated


def analyze_transcript(transcript: str, target_count: int = None) -> List[Dict[str, Any]]:
    """
    Convenience function to analyze a transcript.
    
    Args:
        transcript: Full transcript text with timestamps
        target_count: Number of highlights to find
        
    Returns:
        List of highlight dictionaries
    """
    analyzer = GeminiAnalyzer()
    return analyzer.analyze_transcript(transcript, target_count)


# CLI test
if __name__ == "__main__":
    import sys
    from vtt_parser import get_full_transcript
    
    logging.basicConfig(level=logging.INFO)
    
    if len(sys.argv) < 2:
        print("Usage: python gemini_analyzer.py <path_to_vtt_file>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    transcript = get_full_transcript(file_path)
    
    print(f"Transcript length: {len(transcript)} chars")
    print("Analyzing...")
    
    highlights = analyze_transcript(transcript)
    
    print(f"\nFound {len(highlights)} highlights:\n")
    for i, h in enumerate(highlights, 1):
        print(f"{i}. [{h['category']}] {h['title']}")
        print(f"   Time: {h['start_time']} - {h['end_time']}")
        print(f"   Reason: {h['reasoning'][:100]}...")
        print()
