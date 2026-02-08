"""
VTT Parser - Parse WebVTT files into structured segments.
Self-contained utility for extracting timestamped transcript data.
"""
import re
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class TranscriptSegment:
    """A single segment from a VTT file."""
    index: int
    start_time: str  # HH:MM:SS.mmm format
    end_time: str    # HH:MM:SS.mmm format
    text: str
    speaker: Optional[str] = None
    
    def start_seconds(self) -> float:
        """Convert start time to seconds."""
        return _time_to_seconds(self.start_time)
    
    def end_seconds(self) -> float:
        """Convert end time to seconds."""
        return _time_to_seconds(self.end_time)


def _time_to_seconds(time_str: str) -> float:
    """Convert HH:MM:SS.mmm or MM:SS.mmm to seconds."""
    parts = time_str.replace(',', '.').split(':')
    if len(parts) == 3:
        hours, minutes, seconds = parts
        return int(hours) * 3600 + int(minutes) * 60 + float(seconds)
    elif len(parts) == 2:
        minutes, seconds = parts
        return int(minutes) * 60 + float(seconds)
    else:
        return float(parts[0])


def _seconds_to_time(seconds: float) -> str:
    """Convert seconds to HH:MM:SS format."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def parse_vtt(file_path: str) -> List[TranscriptSegment]:
    """
    Parse a WebVTT file into a list of TranscriptSegment objects.
    
    Args:
        file_path: Path to the .vtt file
        
    Returns:
        List of TranscriptSegment objects with timestamps and text
    """
    segments = []
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Remove BOM if present and normalize line endings
    content = content.replace('\ufeff', '').replace('\r\n', '\n').replace('\r', '\n')
    
    # Split into blocks (separated by blank lines)
    blocks = re.split(r'\n\n+', content)
    
    # Pattern for timestamp lines: 00:00:44.740 --> 00:00:45.980
    timestamp_pattern = re.compile(
        r'(\d{1,2}:\d{2}:\d{2}[\.,]\d{3})\s*-->\s*(\d{1,2}:\d{2}:\d{2}[\.,]\d{3})'
    )
    
    # Pattern for speaker: "Nathan Wang: text"
    speaker_pattern = re.compile(r'^([^:]+):\s*(.+)$', re.DOTALL)
    
    segment_index = 0
    
    for block in blocks:
        block = block.strip()
        if not block or block == 'WEBVTT':
            continue
        
        lines = block.split('\n')
        
        # Find timestamp line
        timestamp_line = None
        timestamp_idx = -1
        
        for i, line in enumerate(lines):
            if timestamp_pattern.search(line):
                timestamp_line = line
                timestamp_idx = i
                break
        
        if not timestamp_line:
            continue
        
        # Extract timestamps
        match = timestamp_pattern.search(timestamp_line)
        if not match:
            continue
        
        start_time = match.group(1).replace(',', '.')
        end_time = match.group(2).replace(',', '.')
        
        # Extract text (everything after timestamp line)
        text_lines = lines[timestamp_idx + 1:]
        text = ' '.join(line.strip() for line in text_lines if line.strip())
        
        if not text:
            continue
        
        # Extract speaker if present
        speaker = None
        speaker_match = speaker_pattern.match(text)
        if speaker_match:
            speaker = speaker_match.group(1).strip()
            text = speaker_match.group(2).strip()
        
        segment_index += 1
        segments.append(TranscriptSegment(
            index=segment_index,
            start_time=start_time,
            end_time=end_time,
            text=text,
            speaker=speaker
        ))
    
    return segments


def get_full_transcript(file_path: str, include_timestamps: bool = True) -> str:
    """
    Get the full transcript as a single string with optional timestamps.
    
    Args:
        file_path: Path to the .vtt file
        include_timestamps: Whether to include [HH:MM:SS] markers
        
    Returns:
        Full transcript text
    """
    segments = parse_vtt(file_path)
    
    lines = []
    for seg in segments:
        if include_timestamps:
            # Convert to HH:MM:SS format (without milliseconds)
            time_marker = _seconds_to_time(seg.start_seconds())
            lines.append(f"[{time_marker}] {seg.text}")
        else:
            lines.append(seg.text)
    
    return '\n'.join(lines)


def find_segments_in_range(
    segments: List[TranscriptSegment], 
    start_time: str, 
    end_time: str
) -> List[TranscriptSegment]:
    """
    Find all segments within a time range.
    
    Args:
        segments: List of TranscriptSegment objects
        start_time: Start time in HH:MM:SS format
        end_time: End time in HH:MM:SS format
        
    Returns:
        List of segments within the range
    """
    start_sec = _time_to_seconds(start_time)
    end_sec = _time_to_seconds(end_time)
    
    return [
        seg for seg in segments
        if seg.start_seconds() >= start_sec and seg.end_seconds() <= end_sec
    ]


def get_transcript_duration(segments: List[TranscriptSegment]) -> float:
    """Get total duration of transcript in seconds."""
    if not segments:
        return 0.0
    return segments[-1].end_seconds() - segments[0].start_seconds()


# CLI test
if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python vtt_parser.py <path_to_vtt_file>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    segments = parse_vtt(file_path)
    
    print(f"Parsed {len(segments)} segments")
    print(f"Duration: {get_transcript_duration(segments) / 60:.1f} minutes")
    print(f"\nFirst segment: {segments[0]}")
    print(f"Last segment: {segments[-1]}")
