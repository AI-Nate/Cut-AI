"""
Video Clipper - Extract video segments using FFmpeg.
Self-contained utility for fast, lossless video clipping.
Supports optional subtitle burn-in from VTT transcripts.
"""
import os
import shutil
import subprocess
import logging
import tempfile
from typing import Optional, List, Dict

logger = logging.getLogger(__name__)

# Prefer ffmpeg-full (has libass for subtitles), fall back to standard ffmpeg
FFMPEG_FULL = "/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg"
FFPROBE_FULL = "/opt/homebrew/opt/ffmpeg-full/bin/ffprobe"
FFMPEG_PATH = FFMPEG_FULL if os.path.exists(FFMPEG_FULL) else "ffmpeg"
FFPROBE_PATH = FFPROBE_FULL if os.path.exists(FFPROBE_FULL) else "ffprobe"


def _time_to_seconds(time_str: str) -> float:
    """Convert HH:MM:SS or HH:MM:SS.mmm to seconds."""
    parts = time_str.replace(',', '.').split(':')
    if len(parts) == 3:
        hours, minutes, seconds = parts
        return int(hours) * 3600 + int(minutes) * 60 + float(seconds)
    elif len(parts) == 2:
        minutes, seconds = parts
        return int(minutes) * 60 + float(seconds)
    else:
        return float(parts[0])


def _seconds_to_ffmpeg_time(seconds: float) -> str:
    """Convert seconds to FFmpeg-compatible time format."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:06.3f}"


def clip_video(
    input_path: str,
    output_path: str,
    start_time: str,
    end_time: str,
    padding_seconds: float = 0.5
) -> bool:
    """
    Extract a segment from a video file using FFmpeg.
    
    Args:
        input_path: Path to source video
        output_path: Path for output clip
        start_time: Start time (HH:MM:SS format)
        end_time: End time (HH:MM:SS format)
        padding_seconds: Extra time to add before/after clip
        
    Returns:
        True if successful, False otherwise
    """
    # Validate input
    if not os.path.exists(input_path):
        logger.error(f"Input video not found: {input_path}")
        return False
    
    # Create output directory if needed
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Convert times to seconds
    start_sec = max(0, _time_to_seconds(start_time) - padding_seconds)
    end_sec = _time_to_seconds(end_time) + padding_seconds
    duration = end_sec - start_sec
    
    # Build FFmpeg command
    # Using -c copy for fast, lossless extraction
    # -avoid_negative_ts make_zero helps with keyframe alignment
    cmd = [
        FFMPEG_PATH,
        '-y',  # Overwrite output
        '-ss', _seconds_to_ffmpeg_time(start_sec),  # Start time (before -i for fast seeking)
        '-i', input_path,
        '-t', str(duration),  # Duration
        '-c', 'copy',  # Copy streams without re-encoding
        '-avoid_negative_ts', 'make_zero',
        output_path
    ]
    
    logger.info(f"Clipping: {start_time} - {end_time} ({duration:.1f}s)")
    logger.debug(f"Command: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=120  # 2 minute timeout
        )
        
        if result.returncode != 0:
            logger.error(f"FFmpeg error: {result.stderr}")
            return False
        
        # Verify output exists and has reasonable size
        if os.path.exists(output_path) and os.path.getsize(output_path) > 1000:
            logger.info(f"Created clip: {output_path}")
            return True
        else:
            logger.error(f"Output file missing or too small: {output_path}")
            return False
            
    except subprocess.TimeoutExpired:
        logger.error("FFmpeg timed out")
        return False
    except FileNotFoundError:
        logger.error("FFmpeg not found. Install with: brew install ffmpeg")
        return False
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return False


def _generate_srt_content(
    segments: List[Dict],
    clip_start_sec: float,
    max_words_per_subtitle: int = 12,
    max_chars_per_line: int = 42,
    content_start_sec: float = None
) -> str:
    """
    Generate SRT subtitle content from transcript segments.
    Splits long text into shorter, readable chunks while maintaining audio sync.

    Args:
        segments: List of segment dicts with start_sec, end_sec, text
        clip_start_sec: Start time of clip in seconds (to offset timestamps)
        max_words_per_subtitle: Maximum words per subtitle block (default 12)
        max_chars_per_line: Maximum characters per line for word wrapping (default 42)
        content_start_sec: Actual highlight start in absolute seconds (before padding).
            Segments ending before this are skipped to avoid subtitle bleed at clip start.

    Returns:
        SRT formatted string
    """
    def format_srt_time(secs):
        """Format seconds to SRT timestamp format HH:MM:SS,mmm"""
        secs = max(0, secs)
        h = int(secs // 3600)
        m = int((secs % 3600) // 60)
        s = int(secs % 60)
        ms = int((secs % 1) * 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
    
    def wrap_text(text: str, max_chars: int) -> str:
        """Wrap text to max characters per line, breaking on word boundaries."""
        words = text.split()
        lines = []
        current_line = []
        current_length = 0
        
        for word in words:
            word_length = len(word)
            # +1 for space between words
            if current_length + word_length + (1 if current_line else 0) <= max_chars:
                current_line.append(word)
                current_length += word_length + (1 if len(current_line) > 1 else 0)
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                current_line = [word]
                current_length = word_length
        
        if current_line:
            lines.append(' '.join(current_line))
        
        # Limit to 2 lines max for readability
        return '\n'.join(lines[:2])
    
    def split_into_chunks(text: str, start_sec: float, end_sec: float, max_words: int) -> List[Dict]:
        """Split long text into smaller chunks with proportional timing."""
        words = text.split()
        if len(words) <= max_words:
            return [{'text': text, 'start': start_sec, 'end': end_sec}]
        
        chunks = []
        total_words = len(words)
        duration = end_sec - start_sec
        
        # Split into chunks of max_words
        for i in range(0, total_words, max_words):
            chunk_words = words[i:i + max_words]
            chunk_text = ' '.join(chunk_words)
            
            # Calculate proportional timing for this chunk
            chunk_start = start_sec + (i / total_words) * duration
            chunk_end = start_sec + (min(i + max_words, total_words) / total_words) * duration
            
            chunks.append({
                'text': chunk_text,
                'start': chunk_start,
                'end': chunk_end
            })
        
        return chunks
    
    # Use content_start_sec to filter out pre-padding segments
    effective_content_start = content_start_sec if content_start_sec is not None else clip_start_sec

    srt_entries = []
    subtitle_index = 1

    for seg in segments:
        # Skip segments that started before the actual highlight start.
        # These boundary-crossing segments have text from before the clip
        # and would cause subtitle bleed/flash at the beginning.
        if seg['start_sec'] < effective_content_start:
            continue

        # Calculate relative timestamps (offset from clip start)
        seg_start = seg['start_sec'] - clip_start_sec
        seg_end = seg['end_sec'] - clip_start_sec

        # Skip segments completely outside the clip range
        if seg_end < 0:
            continue

        # Skip if segment is too short
        if seg_end - seg_start < 0.1:
            continue

        # Split long text into readable chunks
        chunks = split_into_chunks(seg['text'], seg_start, seg_end, max_words_per_subtitle)
        
        for chunk in chunks:
            # Word wrap for display
            wrapped_text = wrap_text(chunk['text'], max_chars_per_line)
            
            srt_entries.append(str(subtitle_index))
            srt_entries.append(f"{format_srt_time(chunk['start'])} --> {format_srt_time(chunk['end'])}")
            srt_entries.append(wrapped_text)
            srt_entries.append("")  # Blank line between entries
            subtitle_index += 1
    
    return "\n".join(srt_entries)


def _generate_translated_srt_content(
    segments: List[Dict],
    clip_start_sec: float,
    target_language: str = "Chinese",
    max_words_per_subtitle: int = 12,
    max_chars_per_line: int = 42,
    content_start_sec: float = None
) -> str:
    """
    Generate translated-only SRT subtitle content (Chinese only, no English).
    Uses Gemini 3.0 Pro for translation.

    Args:
        segments: List of segment dicts with start_sec, end_sec, text
        clip_start_sec: Start time of clip in seconds (to offset timestamps)
        target_language: Language to translate to (default: Chinese)
        max_words_per_subtitle: Maximum words per subtitle block (default 12)
        max_chars_per_line: Maximum characters per line for word wrapping (default 42)
        content_start_sec: Actual highlight start in absolute seconds (before padding).
            Segments ending before this are skipped to avoid subtitle bleed at clip start.

    Returns:
        SRT formatted string with translated-only subtitles
    """
    from gemini_translator import translate_texts

    # Use content_start_sec to filter out pre-padding segments
    effective_content_start = content_start_sec if content_start_sec is not None else clip_start_sec

    def format_srt_time(secs):
        secs = max(0, secs)
        h = int(secs // 3600)
        m = int((secs % 3600) // 60)
        s = int(secs % 60)
        ms = int((secs % 1) * 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

    def split_into_chunks(text: str, start_sec: float, end_sec: float, max_words: int) -> List[Dict]:
        words = text.split()
        if len(words) <= max_words:
            return [{'text': text, 'start': start_sec, 'end': end_sec}]

        chunks = []
        total_words = len(words)
        duration = end_sec - start_sec

        for i in range(0, total_words, max_words):
            chunk_words = words[i:i + max_words]
            chunk_text = ' '.join(chunk_words)
            chunk_start = start_sec + (i / total_words) * duration
            chunk_end = start_sec + (min(i + max_words, total_words) / total_words) * duration
            chunks.append({'text': chunk_text, 'start': chunk_start, 'end': chunk_end})

        return chunks

    # First pass: collect all chunks for batch translation
    all_chunks = []

    for seg in segments:
        # Skip segments that started before the actual highlight start.
        if seg['start_sec'] < effective_content_start:
            continue

        seg_start = seg['start_sec'] - clip_start_sec
        seg_end = seg['end_sec'] - clip_start_sec

        if seg_end < 0:
            continue

        if seg_end - seg_start < 0.1:
            continue

        chunks = split_into_chunks(seg['text'], seg_start, seg_end, max_words_per_subtitle)
        all_chunks.extend(chunks)

    if not all_chunks:
        return ""

    # Batch translate all chunks
    english_texts = [chunk['text'] for chunk in all_chunks]
    logger.info(f"Translating {len(english_texts)} subtitle chunks to {target_language}...")
    translated_texts = translate_texts(english_texts, target_language)

    # Generate SRT with translated text only
    srt_entries = []
    subtitle_index = 1

    for i, chunk in enumerate(all_chunks):
        chinese_text = translated_texts[i] if i < len(translated_texts) else ""
        if not chinese_text:
            continue

        srt_entries.append(str(subtitle_index))
        srt_entries.append(f"{format_srt_time(chunk['start'])} --> {format_srt_time(chunk['end'])}")
        srt_entries.append(chinese_text)
        srt_entries.append("")  # Blank line between entries
        subtitle_index += 1

    return "\n".join(srt_entries)


def clip_video_with_subtitles(
    input_path: str,
    output_path: str,
    start_time: str,
    end_time: str,
    segments: List[Dict],
    padding_seconds: float = 0.5,
    font_size: int = 24,
    font_color: str = "white",
    outline_color: str = "black",
    position: str = "bottom",
    translate_to: str = None
) -> bool:
    """
    Extract a video segment with burned-in subtitles.
    
    Args:
        input_path: Path to source video
        output_path: Path for output clip
        start_time: Start time (HH:MM:SS format)
        end_time: End time (HH:MM:SS format)
        segments: List of transcript segment dicts with start_sec, end_sec, text
        padding_seconds: Extra time to add before/after clip
        font_size: Subtitle font size (default 24)
        font_color: Subtitle text color (default white)
        outline_color: Subtitle outline color (default black)
        position: Subtitle position - "bottom", "top", or "center"
        translate_to: Target language for bilingual subtitles (e.g., "Chinese")
        
    Returns:
        True if successful, False otherwise
    """
    # Validate input
    if not os.path.exists(input_path):
        logger.error(f"Input video not found: {input_path}")
        return False
    
    # Create output directory if needed
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Convert times to seconds
    content_start = _time_to_seconds(start_time)  # Actual highlight start (unpadded)
    start_sec = max(0, content_start - padding_seconds)  # Padded clip start
    end_sec = _time_to_seconds(end_time) + padding_seconds
    duration = end_sec - start_sec

    # Generate subtitle file (translated SRT or English SRT)
    # Pass content_start_sec so subtitles don't bleed into the padding at clip start
    if translate_to is not None:
        subtitle_content = _generate_translated_srt_content(
            segments, start_sec, translate_to, content_start_sec=content_start)
    else:
        subtitle_content = _generate_srt_content(
            segments, start_sec, content_start_sec=content_start)
    file_suffix = '.srt'
    
    if not subtitle_content.strip():
        logger.warning("No subtitle content generated, clipping without subtitles")
        return clip_video(input_path, output_path, start_time, end_time, padding_seconds)
    
    # Write subtitle file to a simple path in current directory to avoid escaping issues
    srt_filename = f"_temp_subs{file_suffix}"
    with open(srt_filename, 'w', encoding='utf-8') as f:
        f.write(subtitle_content)

    try:
        # Use 'subtitles' filter for SRT with custom styling
        if position == "top":
            margin_v = 40
            alignment = 6
        elif position == "center":
            margin_v = 0
            alignment = 5
        else:
            margin_v = 40
            alignment = 2

        force_style = (
            f"FontSize={font_size},"
            "PrimaryColour=&H00FFFFFF,"
            "OutlineColour=&H00000000,"
            "BorderStyle=3,"
            "Outline=2,"
            "Shadow=1,"
            f"MarginV={margin_v},"
            f"Alignment={alignment}"
        )
        vf_filter = f"subtitles='{srt_filename}':force_style='{force_style}'"

        # Build shell command string for proper escaping (matching add_subtitles_to_clips.py pattern)
        cmd_str = (
            f'{FFMPEG_PATH} -y '
            f'-ss {_seconds_to_ffmpeg_time(start_sec)} '
            f'-i "{input_path}" '
            f'-t {duration} '
            f'-vf "{vf_filter}" '
            f'-c:v libx264 -preset fast -crf 23 -c:a aac -b:a 128k '
            f'"{output_path}"'
        )

        logger.info(f"Clipping with subtitles: {start_time} - {end_time} ({duration:.1f}s)")

        result = subprocess.run(
            cmd_str,
            shell=True,
            capture_output=True,
            text=True,
            timeout=300  # 5 minute timeout for encoding
        )

        if result.returncode != 0:
            logger.error(f"FFmpeg error: {result.stderr}")
            return False

        if os.path.exists(output_path) and os.path.getsize(output_path) > 1000:
            logger.info(f"Created clip with subtitles: {output_path}")
            return True
        else:
            logger.error(f"Output file missing or too small: {output_path}")
            return False

    except subprocess.TimeoutExpired:
        logger.error("FFmpeg timed out during subtitle encoding")
        return False
    except FileNotFoundError:
        logger.error("FFmpeg not found. Install with: brew install ffmpeg")
        return False
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return False
    finally:
        # Clean up temp file
        if os.path.exists(srt_filename):
            os.remove(srt_filename)


def get_video_duration(video_path: str) -> Optional[float]:
    """
    Get the duration of a video file in seconds.
    
    Args:
        video_path: Path to video file
        
    Returns:
        Duration in seconds, or None if failed
    """
    cmd = [
        FFPROBE_PATH,
        '-v', 'quiet',
        '-show_entries', 'format=duration',
        '-of', 'csv=p=0',
        video_path
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            return float(result.stdout.strip())
    except Exception as e:
        logger.error(f"Failed to get video duration: {e}")
    
    return None


def validate_ffmpeg() -> bool:
    """Check if FFmpeg is available."""
    try:
        result = subprocess.run(
            [FFMPEG_PATH, '-version'],
            capture_output=True,
            timeout=10
        )
        return result.returncode == 0
    except:
        return False


# CLI test
if __name__ == "__main__":
    import sys
    
    logging.basicConfig(level=logging.INFO)
    
    if len(sys.argv) < 5:
        print("Usage: python video_clipper.py <input> <output> <start> <end>")
        print("Example: python video_clipper.py video.mp4 clip.mp4 00:05:00 00:07:30")
        sys.exit(1)
    
    input_path, output_path, start, end = sys.argv[1:5]
    
    if not validate_ffmpeg():
        print("ERROR: FFmpeg not installed. Run: brew install ffmpeg")
        sys.exit(1)
    
    success = clip_video(input_path, output_path, start, end)
    sys.exit(0 if success else 1)
