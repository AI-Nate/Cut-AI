"""
Cut-AI Configuration
Load environment variables and define prompts for highlight extraction.
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
VERTEX_AI_API_KEY = os.getenv("VERTEX_AI_API_KEY")
GOOGLE_CLOUD_PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")

# Model Configuration
# Google retires model names over time. If you get a 404, set GEMINI_MODEL in .env
# to a current one instead of editing this file.
GEMINI_MODEL = os.getenv("GEMINI_MODEL") or "gemini-3.5-flash"

# Clip Configuration
MIN_CLIP_DURATION_SECONDS = 90   # 1.5 minutes
MAX_CLIP_DURATION_SECONDS = 180  # 3 minutes
TARGET_HIGHLIGHTS_COUNT = 7  # Target 7 viral clips

# Output paths
OUTPUT_DIR = "output"
HIGHLIGHTS_FILE = "highlights.json"

# Highlight extraction prompt - optimized for viral content selection
HIGHLIGHT_EXTRACTION_PROMPT = """You are a viral content strategist and expert video editor identifying the most shareable, attention-grabbing moments from an educational video about AI coding and building AI apps.

CONTEXT: This is an educational video recording about AI coding tools and building AI-powered apps. The audience includes non-technical product managers, beginners, and developers wanting to leverage AI.

TASK: Find exactly {target_count} standalone segments (1.5-3 minutes each) that have the highest viral potential for platforms like YouTube Shorts, TikTok, LinkedIn, and X/Twitter.

VIRAL CONTENT CRITERIA (prioritize these):
1. **Strong Hook** — The segment opens with a surprising statement, bold claim, counterintuitive insight, or compelling story that instantly grabs attention in the first 5-10 seconds.
2. **Emotional Resonance** — Content that triggers curiosity, awe, inspiration, or "I need to try this" urgency. Personal stories, real-world examples, and relatable frustrations are gold.
3. **Quotable/Shareable Moments** — Contains a memorable phrase, framework, or mental model people would screenshot or share (e.g., "You become an architect, not a coder", "Driving without a map").
4. **Practical Value** — Actionable advice viewers can immediately apply. "How-to" moments, tool recommendations, workflow tips, specific prompts.
5. **Contrarian/Bold Takes** — Opinions that challenge conventional wisdom or make people debate (e.g., "You don't need a CS degree", "Don't read tutorials, just build").
6. **Storytelling** — Personal anecdotes with narrative arc (problem → action → outcome), especially real examples of AI automating tasks.
7. **Trend Relevance** — Content touching trending topics: AI agents, vibe coding, superpower individual, autonomous AI, 10X productivity.

CATEGORIES:
1. **viral_story**: Personal stories, real-world examples, compelling narratives with emotional impact
2. **viral_insight**: Bold takes, counterintuitive frameworks, quotable wisdom, mental models
3. **viral_practical**: Actionable how-to content, tool comparisons, specific workflow tips

SELECTION RULES:
- ✅ Self-contained (makes sense without watching the full video)
- ✅ Opens with a natural hook or attention-grabbing statement
- ✅ Has a clear takeaway or punchline
- ✅ Would make someone stop scrolling on social media
- ✅ Length: 1.5-3 minutes (roughly 200-450 words of transcript)
- ❌ EXCLUDE: Q&A back-and-forth with audience, technical setup issues, "let me share my screen", course pricing/promotions, discount codes, greetings/goodbyes, "can you see my screen", filler words sections

TRANSCRIPT:
{transcript}

OUTPUT FORMAT: Return a valid JSON array with exactly {target_count} highlights. Each highlight must have:
{{
  "start_time": "HH:MM:SS",
  "end_time": "HH:MM:SS",
  "title": "Catchy, scroll-stopping title (5-10 words)",
  "category": "viral_story" or "viral_insight" or "viral_practical",
  "hook": "The opening line or moment that grabs attention (quote from transcript)",
  "reasoning": "2-3 sentences explaining why this segment has viral potential",
  "key_points": ["Point 1", "Point 2", "Point 3"],
  "viral_score": 1-10
}}

Sort by viral_score descending (most viral first). Return ONLY the JSON array, no additional text or markdown formatting."""
