# Cut-AI

Automatically extract viral highlight clips from long-form video recordings using AI.

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

## What It Does

Cut-AI takes a long video recording and its VTT transcript, uses **Gemini** to identify the most shareable 2-3 minute segments, then clips them from the source video using FFmpeg.

The default data source is a **Zoom meeting recording** — Zoom provides both the MP4 video and a VTT transcript file when cloud recording is enabled. However, Cut-AI works with any video + VTT transcript pair, so you can adapt it to webinars, lectures, podcasts, live streams, or any other long-form recording.

The three-phase pipeline:

1. **Analyze** — AI reads the transcript and selects the top highlight segments ranked by viral potential
2. **Clip** — FFmpeg extracts each segment as a standalone MP4, optionally with burned-in subtitles
3. **Draft** — Claude generates platform-specific content (titles, descriptions, hooks) for 7 social platforms

## Features

- **AI-powered highlight detection** — Gemini scores segments on hook strength, emotional resonance, shareability, and practical value
- **Dual-language subtitles** — Burn in English-only or bilingual (English + translated) subtitles using ASS formatting
- **Multi-platform content drafts** — Generate optimized posts for YouTube, TikTok, LinkedIn, X/Twitter, Instagram, Facebook, and Threads
- **Claude Code skill** — Run the full pipeline with a single `/viral-clips` command
- **Manual review step** — Edit the generated `highlights.json` before clipping to curate your selections

## Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/AI-Nate/Cut-AI.git
cd Cut-AI

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up your environment variables
cp .env.example .env
# Edit .env with your Vertex AI API key and GCP project ID
```

## Usage

### Prepare your data

Place your video and transcript files in `data/<session>/`:

```
data/020725/
├── video.mp4         # Zoom recording (or any video file)
└── transcript.vtt    # Zoom VTT transcript (or any WebVTT file)
```

**Using Zoom?** Enable cloud recording in your Zoom settings. After the meeting ends, download the MP4 and VTT files from the Zoom web portal.

**Using another source?** Any MP4 video paired with a WebVTT (`.vtt`) transcript will work. Tools like [Whisper](https://github.com/openai/whisper) can generate VTT files from audio if you don't already have a transcript.

### Step 1: Analyze a transcript

```bash
python script/cut_ai.py analyze \
  --transcript data/<session>/transcript.vtt \
  --output output/<session>/highlights.json
```

This sends the transcript to Gemini, which returns a ranked list of highlight segments. Review and edit the generated `highlights.json` before proceeding.

### Step 2: Clip highlights from video

```bash
# Plain clips (no subtitles)
python script/cut_ai.py clip \
  --video data/<session>/video.mp4 \
  --highlights output/<session>/highlights.json

# With English subtitles burned in
python script/cut_ai.py clip \
  --video data/<session>/video.mp4 \
  --highlights output/<session>/highlights.json \
  --subtitles data/<session>/transcript.vtt

# With bilingual subtitles (English + Chinese)
python script/cut_ai.py clip \
  --video data/<session>/video.mp4 \
  --highlights output/<session>/highlights.json \
  --subtitles data/<session>/transcript.vtt \
  --translate Chinese
```

### Step 3: Generate dual-language clip sets

```bash
python script/cut_ai.py clip_dual \
  --video data/<session>/video.mp4 \
  --highlights output/<session>/highlights.json \
  --subtitles data/<session>/transcript.vtt \
  --output output/<session>
```

This creates `English/` and `Chinese/` subdirectories with separate clip sets.

### Claude Code skill (full pipeline)

If you use [Claude Code](https://claude.ai/code), the `/viral-clips` skill runs the entire analyze → clip → draft pipeline:

```
/viral-clips data/<session>
```

## Project Structure

```
Cut-AI/
├── script/
│   ├── cut_ai.py              # CLI entrypoint (analyze, clip, clip_dual)
│   ├── config.py              # Configuration, API keys, Gemini prompt
│   ├── vtt_parser.py          # WebVTT transcript parser
│   ├── gemini_analyzer.py     # Gemini API wrapper for highlight detection
│   ├── gemini_translator.py   # Gemini-powered subtitle translation
│   ├── video_clipper.py       # FFmpeg wrapper for video clipping
│   └── extract_transcripts.py # Per-clip transcript extraction
├── docs/
│   ├── viral_content_guide.md # Viral content frameworks and scoring rubric
│   └── platform_content_tips.md # Platform-specific formatting rules
├── .claude/
│   └── skills/
│       └── viral-clips        # Claude Code skill definition
├── CLAUDE.md                  # Claude Code project instructions
├── .env.example               # Environment variable template
├── requirements.txt           # Python dependencies
├── LICENSE                    # MIT License
└── README.md
```

## How It Works

1. **VTT parsing** — `vtt_parser.py` reads WebVTT files into structured `TranscriptSegment` objects with timestamps, speaker detection, and text
2. **AI analysis** — `gemini_analyzer.py` sends the full transcript to Gemini with a detailed prompt that scores segments on viral potential (hook strength, emotional resonance, quotability, practical value, trend relevance)
3. **Highlight curation** — The AI returns a JSON array of highlights with timestamps, titles, categories (`viral_story`, `viral_insight`, `viral_practical`), and viral scores. This is saved for manual review
4. **Video clipping** — `video_clipper.py` uses FFmpeg in two modes: fast lossless copy (`-c copy`) for plain clips, or re-encoding with `libx264` to burn in SRT/ASS subtitles
5. **Translation** — `gemini_translator.py` batch-translates subtitle text via Gemini with in-memory caching for bilingual subtitle generation

## Prerequisites

- **Python 3.11+**
- **FFmpeg** — Install with `brew install ffmpeg` (macOS) or `apt install ffmpeg` (Linux)
- **Google Cloud project** with Vertex AI API enabled
- **Vertex AI API key** — Generate from your GCP console

## Configuration

All configuration lives in `script/config.py` and `.env`:

| Variable | Source | Description |
|---|---|---|
| `VERTEX_AI_API_KEY` | `.env` | Your Vertex AI API key |
| `GOOGLE_CLOUD_PROJECT` | `.env` | Your GCP project ID |
| `GEMINI_MODEL` | `.env` (optional) | Model name (default: `gemini-3.5-flash`). Google retires old names; if you get a 404, set a current one here |
| `MIN_CLIP_DURATION_SECONDS` | `config.py` | Minimum clip length (default: 90s) |
| `MAX_CLIP_DURATION_SECONDS` | `config.py` | Maximum clip length (default: 180s) |
| `TARGET_HIGHLIGHTS_COUNT` | `config.py` | Number of clips to extract (default: 7) |

## Platform Support

Content drafts are optimized for these platforms:

| Platform | Format |
|---|---|
| YouTube Shorts | Vertical video, title + description |
| TikTok | Short-form, hook-driven captions |
| LinkedIn | Professional framing, thought leadership |
| X / Twitter | Thread-ready, concise takes |
| Instagram Reels | Visual-first, hashtag strategy |
| Facebook | Engagement-optimized, longer captions |
| Threads | Conversational, community-oriented |

## Who made this

Cut-AI is made by the founder of [Ipsion](https://ipsion.ai/?utm_source=github&utm_medium=oss&utm_campaign=cut-ai), a hosted team of AI agents that research, write and
follow up for you. Cut-AI is a separate, free tool: you do not need Ipsion to use it.
If you want help with the posts around your clips, [try Ipsion](https://ipsion.ai/?utm_source=github&utm_medium=oss&utm_campaign=cut-ai).

More free tools: [Ipsion Labs](https://ipsion.ai/labs/?utm_source=github&utm_medium=oss&utm_campaign=cut-ai)

## License

[MIT](LICENSE)
